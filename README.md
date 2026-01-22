# Discord Selfbot

**⚠️ WARNING: Selfbots are against Discord's Terms of Service. Use at your own risk!**

This selfbot controls your Discord account to automatically send commands in specific servers/channels.

## What it does
- Logs into your Discord account
- Finds "Ron Gaming" server
- Goes to #casino channel  
- Sends `!!work` then `!!dep all` (both together)
- Waits 7 minutes
- Repeats the cycle continuously

## Setup

### 1. Install dependencies
```bash
pip install discord.py-self python-dotenv
```

### 2. Get your Discord token
1. Open Discord in browser (not app)
2. Press F12 to open Developer Tools
3. Go to Network tab
4. Send any message in Discord
5. Look for a request and find the "Authorization" header
6. Copy the token (starts with "mfa." or similar)

### 3. Configure
1. Copy `.env.example` to `.env`
2. Add your token to `.env`
3. Modify `config.py` if needed (server/channel names)

### 4. Run
```bash
python selfbot.py
```

## Features
- Automatic server/channel detection
- Error handling and retries
- Detailed logging
- Configurable timing

## Risks
- **Account suspension/ban** - Discord prohibits selfbots
- **Rate limiting** - Too many requests can get you temporarily blocked
- **Detection** - Discord actively looks for automated behavior

Use responsibly and consider the risks!