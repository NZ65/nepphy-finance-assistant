import os
import sys
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Akses folder utama untuk import
sys.path.append('..')
from gemini_handler import ask_nepphy

load_dotenv(dotenv_path='../.env')
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Halo! Saya **Nepphy**. Siap membantu mengelola keuanganmu. Apa yang ingin kamu catat hari ini?")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    # Kirim ke Gemini untuk diproses
    response = ask_nepphy(user_text)
    await update.message.reply_text(response)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("🤖 Nepphy Bot is running...")
    app.run_polling()

if __name__ == '__main__':
    main()
