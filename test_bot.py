import asyncio
import os
from dotenv import load_dotenv
from telegram import Bot

# Load environment variables
load_dotenv()

async def test_bot():
    """Test if the bot token is valid."""
    bot_token = os.getenv('BOT_TOKEN')
    
    if not bot_token:
        print("❌ No BOT_TOKEN found in .env file")
        return
    
    print(f"🔍 Testing bot token: {bot_token[:10]}...")
    
    try:
        bot = Bot(token=bot_token)
        
        # Try to get bot info
        bot_info = await bot.get_me()
        print(f"✅ Bot is working!")
        print(f"🤖 Bot name: {bot_info.first_name}")
        print(f"👤 Username: @{bot_info.username}")
        print(f"🆔 Bot ID: {bot_info.id}")
        
        # Test a simple message (this will fail if bot is not started)
        print("\n📱 Bot is ready to receive messages!")
        print("💡 Go to Telegram and search for your bot to start chatting!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\n🔧 Possible solutions:")
        print("1. Check your internet connection")
        print("2. Verify the bot token is correct")
        print("3. Make sure you got the token from @BotFather")
        print("4. Try again in a few minutes")

if __name__ == "__main__":
    asyncio.run(test_bot()) 