"""
Discord Selfbot - Controls your own Discord account
Sends commands to specific server/channel automatically
"""

import discord
import asyncio
import logging
from datetime import datetime
import os
from dotenv import load_dotenv
import config

# Load environment variables
load_dotenv()

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('selfbot.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class DiscordSelfbot:
    def __init__(self):
        self.client = discord.Client()
        self.target_guild_name = config.SERVER_NAME
        self.target_channel_name = config.CHANNEL_NAME
        self.commands = config.COMMANDS
        self.wait_time = config.WAIT_BETWEEN_COMMANDS
        self.interval = config.RUN_EVERY
        self.is_running = False
        
        # Setup events
        self.client.event(self.on_ready)
        
    async def on_ready(self):
        """Called when client is ready"""
        logger.info(f'Logged in as {self.client.user}')
        
        # Find the target server and channel
        target_guild = None
        for guild in self.client.guilds:
            if guild.name == self.target_guild_name:
                target_guild = guild
                break
        
        if not target_guild:
            logger.error(f"Could not find server: {self.target_guild_name}")
            return
            
        target_channel = None
        for channel in target_guild.channels:
            if channel.name == self.target_channel_name and isinstance(channel, discord.TextChannel):
                target_channel = channel
                break
                
        if not target_channel:
            logger.error(f"Could not find channel: {self.target_channel_name}")
            return
            
        logger.info(f"Found target: {target_guild.name} -> #{target_channel.name}")
        self.target_channel = target_channel
        
        # Start the scheduler
        if not self.is_running:
            self.is_running = True
            asyncio.create_task(self.scheduler_loop())
    
    async def send_commands(self):
        """Send the scheduled commands"""
        if not hasattr(self, 'target_channel'):
            logger.error("Target channel not set")
            return
            
        logger.info("Starting command execution...")
        
        for i, command in enumerate(self.commands):
            try:
                await self.target_channel.send(command)
                logger.info(f"Sent: {command}")
                
                # Wait between commands (except after the last one)
                if i < len(self.commands) - 1:
                    logger.info(f"Waiting {self.wait_time} seconds...")
                    await asyncio.sleep(self.wait_time)
                    
            except Exception as e:
                logger.error(f"Error sending command '{command}': {e}")
        
        logger.info("Command execution completed")
    
    async def scheduler_loop(self):
        """Main scheduler loop - runs every hour"""
        logger.info("Scheduler started - will run every hour")
        
        while True:
            try:
                await self.send_commands()
                logger.info(f"Next execution in {self.interval} seconds (1 hour)")
                await asyncio.sleep(self.interval)
            except Exception as e:
                logger.error(f"Error in scheduler loop: {e}")
                await asyncio.sleep(60)  # Wait 1 minute before retrying
    
    def run(self):
        """Start the selfbot"""
        token = os.getenv('USER_TOKEN')
        if not token:
            logger.error("USER_TOKEN not found in .env file")
            return
            
        try:
            # Note: bot=False is important for selfbots
            self.client.run(token, bot=False)
        except Exception as e:
            logger.error(f"Failed to start selfbot: {e}")

if __name__ == "__main__":
    selfbot = DiscordSelfbot()
    selfbot.run()