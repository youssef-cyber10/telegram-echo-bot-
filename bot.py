!pip install python-telegram-bot nest_asyncio --quiet

import os
import nest_asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

nest_asyncio.apply()

# Set your token as an environment variable for security and best practice
os.environ["TELEGRAM_BOT_TOKEN"] = "8980719330:AAFepR9J_phjZW0tJSzkwrVW1xAHYM-9kaI"
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! I'm a test bot 🤖 I'm working perfectly!")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"You said: {update.message.text}")

def main():
    if not TOKEN:
        print("Error: TELEGRAM_BOT_TOKEN environment variable not set. Please ensure it's configured.")
        return

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    print("Bot is running...")
    app.run_polling(close_loop=False)

if __name__ == "__main__":
    main()
