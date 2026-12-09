import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to KOUMBA AI TRADING BOT!\n\n"
        "Commands:\n"
        "/signal - Get a trading signal\n"
        "/help - Get help\n\n"
        "Signals are for analysis only. "
        "Always manage your risk."
    )

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "KOUMBA AI SIGNAL SERVICE\n\n"
        "Market analysis is not connected yet.\n"
        "Please wait for the analysis engine."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "KOUMBA AI helps provide market analysis.\n"
        "Use /signal to request a signal."
    )

def main():
    if not TOKEN:
        raise ValueError("Telegram bot token is missing!")

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("signal", signal))
    app.add_handler(CommandHandler("help", help_command))

    app.run_polling()

if __name__ == "__main__":
    main()
