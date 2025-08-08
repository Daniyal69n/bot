# 🤖 Telegram Bot

A simple and friendly Telegram bot built with Python and the `python-telegram-bot` library.

## ✨ Features

- **Welcome Message**: Friendly greeting with bot capabilities
- **Help Command**: Shows available commands and features
- **Echo Function**: Repeats back user messages
- **Smart Responses**: Responds intelligently to different types of messages
- **Error Handling**: Robust error handling and logging
- **User-Friendly**: Emoji-rich responses and clear communication

## 🚀 Quick Start

### 1. Prerequisites

- Python 3.7 or higher
- A Telegram account
- A bot token from @BotFather

### 2. Get Your Bot Token

1. Open Telegram and search for `@BotFather`
2. Start a chat with BotFather
3. Send `/newbot` command
4. Follow the instructions to create your bot
5. Copy the bot token (it looks like: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

### 3. Setup

1. **Clone or download this project**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Create environment file**:
   ```bash
   # Copy the example file
   cp env_example.txt .env
   
   # Edit .env and add your bot token
   BOT_TOKEN=your_actual_bot_token_here
   ```

4. **Run the bot**:
   ```bash
   python bot.py
   ```

## 📱 Available Commands

| Command | Description |
|---------|-------------|
| `/start` | Show welcome message and bot introduction |
| `/help` | Display available commands and features |
| `/echo <message>` | Echo back the provided message |

## 💬 Message Handling

The bot responds intelligently to regular messages:

- **Greetings** (`hello`, `hi`, `hey`): Returns a friendly greeting
- **Questions** (messages with `?`): Acknowledges the question
- **Short messages** (< 10 characters): Responds with "Short and sweet! ✨"
- **Other messages**: Thanks the user and shows appreciation

## 🔧 Customization

You can easily customize the bot by modifying `bot.py`:

- **Add new commands**: Create new functions and add CommandHandler
- **Modify responses**: Change the response logic in `handle_message()`
- **Add features**: Integrate with APIs, databases, or other services

## 📁 Project Structure

```
bot/
├── bot.py              # Main bot code
├── requirements.txt    # Python dependencies
├── env_example.txt     # Environment variables example
└── README.md          # This file
```

## 🛠️ Development

### Adding New Commands

```python
async def new_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle new command."""
    await update.message.reply_text("Your response here!")

# Add to main():
application.add_handler(CommandHandler("newcommand", new_command))
```

### Adding Message Filters

```python
# Handle only photo messages
application.add_handler(MessageHandler(filters.PHOTO, handle_photo))

# Handle voice messages
application.add_handler(MessageHandler(filters.VOICE, handle_voice))
```

## 🔒 Security Notes

- **Never commit your `.env` file** to version control
- **Keep your bot token secret** - it's like a password
- **Use environment variables** for sensitive data

## 📚 Resources

- [python-telegram-bot Documentation](https://python-telegram-bot.readthedocs.io/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [@BotFather](https://t.me/botfather) - Create and manage bots

## 🤝 Contributing

Feel free to fork this project and add your own features! Some ideas:

- Add weather information
- Integrate with external APIs
- Add database storage
- Create inline keyboards
- Add file handling

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

**Happy Botting! 🤖✨** 