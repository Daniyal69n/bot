import logging
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Get logger
logger = logging.getLogger(__name__)

# Bot token (from your Telegram screenshot)
BOT_TOKEN = "8354109775:AAGzMLGe0032TWEQJdG4-tpNlx2RMSCk6No"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    user = update.effective_user
    await update.message.reply_html(
        f"Hi {user.mention_html()}! 👋\n\n"
        "I'm your Telegram bot! Here's what I can do:\n"
        "• /start - Show this welcome message\n"
        "• /help - Show available commands\n"
        "• /echo <message> - Echo back your message\n"
        "• Just send me any message and I'll respond!\n\n"
        "Feel free to start chatting with me! 😊"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /help is issued."""
    help_text = """
🤖 **Available Commands:**

/start - Show welcome message
/help - Show this help message
/echo <message> - Echo back your message

💡 **Tip:** You can also just send me any message and I'll respond!

🔧 **Features:**
• Basic message handling
• Command processing
• User-friendly responses
• Error handling

Made with ❤️ using python-telegram-bot
    """
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Echo the user message."""
    if context.args:
        message = ' '.join(context.args)
        await update.message.reply_text(f"🔊 Echo: {message}")
    else:
        await update.message.reply_text("Please provide a message to echo! Usage: /echo <message>")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle incoming messages."""
    user_message = update.message.text
    user = update.effective_user
    
    # Simple response logic
    if user_message.lower() in ['hello', 'hi', 'hey']:
        response = f"Hello {user.first_name}! 👋 How are you today?"
    elif user_message.lower() in ['how are you', 'how are you?']:
        response = "I'm doing great, thanks for asking! 😊 How about you?"
    elif '?' in user_message:
        response = "That's an interesting question! 🤔 I'm still learning, but I'll do my best to help!"
    elif len(user_message) < 10:
        response = "Short and sweet! ✨"
    else:
        response = f"Thanks for your message: '{user_message}' 📝\n\nI'm a simple bot, but I'm here to chat!"
    
    await update.message.reply_text(response)

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Log Errors caused by Updates."""
    logger.warning('Update "%s" caused error "%s"', update, context.error)

async def test_connection():
    """Test if we can connect to Telegram."""
    from telegram import Bot
    try:
        bot = Bot(token=BOT_TOKEN)
        bot_info = await bot.get_me()
        print(f"✅ Bot connection successful!")
        print(f"🤖 Bot name: {bot_info.first_name}")
        print(f"👤 Username: @{bot_info.username}")
        print(f"🆔 Bot ID: {bot_info.id}")
        return True
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False

def main() -> None:
    """Start the bot."""
    print("🤖 Starting Telegram bot...")
    print(f"🔍 Testing connection with token: {BOT_TOKEN[:10]}...")
    
    # Test connection first
    if not asyncio.run(test_connection()):
        print("❌ Cannot connect to Telegram. Check your internet connection.")
        return

    # Create the Application
    application = Application.builder().token(BOT_TOKEN).build()

    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("echo", echo))
    
    # Handle regular messages
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Add error handler
    application.add_error_handler(error_handler)

    # Start the bot
    print("📱 Bot is now running. Press Ctrl+C to stop.")
    print("💡 Go to Telegram and search for @Eearnn_bot to start chatting!")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main() 