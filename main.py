import discord
from discord.ext import commands, tasks
import datetime
import asyncio
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Bot configuration
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Configuration - CHANGE THESE VALUES
TARGET_USER_ID = 337002254043185153  # CHANGE THIS TO THE USER ID YOU WANT TO TROLL
TARGET_CHANNEL_ID = 736525601715912744  # CHANGE THIS TO THE CHANNEL ID WHERE TO SEND MESSAGES
TARGET_DATE = datetime.datetime(2025, 9, 4)  # September 4th, 2024

# Your 3 custom messages - CHANGE THESE TO WHATEVER YOU WANT
MESSAGE_1 = "🔔 a777"
MESSAGE_2 = "ahiya @user! hana nfakrek"
MESSAGE_3 = "⏰ **{days} nhar** 3la  4 September, UWU"

@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    print(f'Bot is in {len(bot.guilds)} guilds')
    
    # Start the daily reminder task
    if not daily_troll.is_running():
        daily_troll.start()

def get_days_remaining():
    """Calculate days remaining until September 4th"""
    now = datetime.datetime.now()
    remaining = TARGET_DATE - now
    return remaining.days

@tasks.loop(hours=24)
async def daily_troll():
    """Send 3 troll messages daily"""
    try:
        channel = bot.get_channel(TARGET_CHANNEL_ID)
        user = bot.get_user(TARGET_USER_ID)
        
        if not channel or not user:
            print("Could not find channel or user")
            return
        
        days_remaining = get_days_remaining()
        
        # Stop if September 4th has passed
        if days_remaining == 0:
            print("tir bzkok")
            await channel.send("tir bzkok")
            
            return
        else:
            # Send the 3 messages
            await channel.send(MESSAGE_1)
            await asyncio.sleep(2)  # Wait 2 seconds between messages
            
            await channel.send(MESSAGE_2.replace("@user", user.mention))
            await asyncio.sleep(2)  # Wait 2 seconds between messages
            
            await channel.send(MESSAGE_3.format(days=days_remaining))
            
            print(f"Sent 3 troll messages to {user.name} in {channel.name}")
        
    except Exception as e:
        print(f"Error sending troll messages: {e}")

@daily_troll.before_loop
async def before_daily_troll():
    """Wait until the next day at 9:00 AM before starting the loop"""
    await bot.wait_until_ready()
    
    # Calculate time until next 9:00 AM
    now = datetime.datetime.now()
    next_run = now.replace(hour=9, minute=0, second=0, microsecond=0)
    
    if now.hour >= 9:
        next_run += datetime.timedelta(days=1)
    
    await asyncio.sleep((next_run - now).total_seconds())

@bot.command(name='test')
async def test_troll(ctx):
    """Test the troll messages"""
    user = bot.get_user(TARGET_USER_ID)
    days_remaining = get_days_remaining()
    
    await ctx.send(MESSAGE_1)
    await asyncio.sleep(1)
    await ctx.send(MESSAGE_2.replace("@user", user.mention if user else "@user"))
    await asyncio.sleep(1)
    await ctx.send(MESSAGE_3.format(days=days_remaining))

@bot.command(name='stop')
async def stop_troll(ctx):
    """Stop the daily troll messages"""
    daily_troll.cancel()
    await ctx.send("⏹️ sf lah issama7")

@bot.command(name='start')
async def start_troll(ctx):
    """Start the daily troll messages"""
    if not daily_troll.is_running():
        daily_troll.start()
        await ctx.send("✅ 9awadha")
    else:
        await ctx.send("❌ rani khadam")

# Run the bot
if __name__ == "__main__":
    TOKEN = os.getenv('DISCORD_TOKEN')
    if not TOKEN:
        print("❌ Error: DISCORD_TOKEN not found in environment variables!")
        print("Please create a .env file with your Discord bot token:")
        print("DISCORD_TOKEN=your_bot_token_here")
    else:
        bot.run(TOKEN)
