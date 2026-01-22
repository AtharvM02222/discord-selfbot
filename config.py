"""
Configuration for Discord Selfbot
"""

# Target server and channel
SERVER_NAME = "Ron Gaming"
CHANNEL_NAME = "casino"

# Commands to run
COMMANDS = [
    "!!work",
    "!!dep all"
]

# Timing (in seconds)
WAIT_BETWEEN_COMMANDS = 7 * 60  # 7 minutes
RUN_EVERY = 60 * 60  # 1 hour

# Safety settings
MAX_RETRIES = 3
RETRY_DELAY = 60  # 1 minute