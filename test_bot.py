from telegram_bot import setup_bot

BOT_TOKEN = "8225106414:AAGxN5SZOIKeOzEIx6Ohtf3Z3QP9jmo2FTI"

if __name__ == "__main__":
    app = setup_bot(BOT_TOKEN)
    app.run_polling()
