from telegram.ext import Updater, CommandHandler

# Bot token from BotFather
TOKEN = "YOUR_TELEGRAM_BOT_API_TOKEN"

# /start command
def start(update, context):
    update.message.reply_text(
        "Welcome to my Telegram Chatbot!\n"
        "You can use the following commands:\n"
        "/help - Show available commands\n"
        "/echo <message> - I will repeat your message"
    )

# /help command
def help_command(update, context):
    update.message.reply_text(
        "Available commands:\n"
        "/start - Welcome message\n"
        "/help - Show this help\n"
        "/echo <message> - Echo back your message"
    )

# /echo command
def echo(update, context):
    if context.args:
        message = " ".join(context.args)
        update.message.reply_text(message)
    else:
        update.message.reply_text("Please provide a message after /echo")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    # Register commands
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("help", help_command))
    dp.add_handler(CommandHandler("echo", echo))

    # Run the bot
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()

