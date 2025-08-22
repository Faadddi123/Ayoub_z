# Discord Reminder Bot

A Discord bot that sends daily reminders to a specific user with a countdown to September 4th, 2024.

## Features

- 🎯 **Targeted Reminders**: Send daily reminders to a specific user
- ⏰ **Daily Countdown**: Shows days remaining until September 4th
- 🔔 **Automatic Scheduling**: Sends reminders at 9:00 AM daily
- 📊 **Status Tracking**: Check reminder status and countdown
- 🎨 **Beautiful Embeds**: Rich Discord embeds with colors and formatting
- ⚙️ **Easy Setup**: Simple commands to configure and manage

## Setup Instructions

### 1. Create a Discord Bot

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and give it a name
3. Go to the "Bot" section in the left sidebar
4. Click "Add Bot"
5. Copy the bot token (you'll need this later)

### 2. Invite Bot to Your Server

1. Go to the "OAuth2" → "URL Generator" section
2. Select "bot" under scopes
3. Select these permissions:
   - Send Messages
   - Use Slash Commands
   - Read Message History
   - Mention Everyone
4. Copy the generated URL and open it in your browser
5. Select your server and authorize the bot

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

1. Create a `.env` file in the project directory
2. Add your bot token:
```
DISCORD_TOKEN=your_actual_bot_token_here
```

### 5. Run the Bot

```bash
python main.py
```

## Usage

### Commands

- `!setup @user` - Setup daily reminders for a specific user
- `!status` - Check the current reminder status
- `!test` - Test the reminder system
- `!stop` - Stop all daily reminders
- `!help` - Show help information

### Example Usage

1. **Setup reminders for a user:**
   ```
   !setup @username
   ```

2. **Check current status:**
   ```
   !status
   ```

3. **Test the reminder:**
   ```
   !test
   ```

4. **Stop reminders:**
   ```
   !stop
   ```

## How It Works

- The bot sends daily reminders at 9:00 AM
- Each reminder includes a countdown to September 4th, 2024
- Reminders are sent as rich Discord embeds with colors and formatting
- The bot automatically calculates days remaining
- Special messages for when the target date arrives or has passed

## Features

### Daily Reminders
- Automatically sent at 9:00 AM every day
- Beautiful Discord embeds with countdown information
- Mentions the target user for attention

### Countdown System
- Calculates days remaining until September 4th
- Special messages for:
  - 1 day remaining
  - Today is the target date
  - Target date has passed

### Error Handling
- Graceful error handling for missing users/channels
- Helpful error messages for invalid commands
- Automatic recovery from connection issues

## Configuration

You can modify the target date by editing the `TARGET_DATE` variable in `main.py`:

```python
TARGET_DATE = datetime.datetime(2024, 9, 4)  # Change this to your desired date
```

## Troubleshooting

### Bot Not Responding
- Check if the bot token is correct in your `.env` file
- Ensure the bot has the necessary permissions in your server
- Verify the bot is online in your server

### Reminders Not Sending
- Use `!status` to check if reminders are active
- Make sure you've run `!setup @user` first
- Check if the target user and channel still exist

### Permission Errors
- Ensure the bot has "Send Messages" permission
- Check if the bot can mention users
- Verify the bot has access to the channel

## Support

If you encounter any issues:
1. Check the console output for error messages
2. Verify your bot token and permissions
3. Make sure all dependencies are installed correctly

## License

This project is open source and available under the MIT License.
