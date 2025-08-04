from fastapi import FastAPI
import threading
from telegram_bot import setup_bot

BOT_TOKEN = "8225106414:AAGxN5SZOIKeOzEIx6Ohtf3Z3QP9jmo2FTI"    

app = FastAPI()

def run_bot():
    print("🚀 Starting Telegram bot...")
    application = setup_bot(BOT_TOKEN)
    application.run_polling()
    print("✅ Bot is now polling for messages.")

@app.on_event("startup")
def startup_event():
    print("🔧 FastAPI is starting up...")
    threading.Thread(target=run_bot, daemon=True).start()
    print("📦 Telegram bot thread started.")

@app.get("/")
def root():
    return {"message": "Telegram Email Bot is running!"}

