from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ConversationHandler,
    ContextTypes,
    filters,
)
from email_utils import send_email

ASK_EMAIL, ASK_SUBJECT, ASK_BODY = range(3)
user_data_store = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Hello! Use /email to send an email.")

async def email_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📨 Enter the recipient's email address:")
    return ASK_EMAIL

async def ask_subject(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_data_store[update.effective_chat.id] = {"email": update.message.text}
    await update.message.reply_text("📝 Enter the subject of the email:")
    return ASK_SUBJECT

async def ask_body(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_data_store[update.effective_chat.id]["subject"] = update.message.text
    await update.message.reply_text("✍️ Now enter the body of the email:")
    return ASK_BODY

async def send_email_now(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_chat.id
    data = user_data_store.get(user_id)

    if data:
        body = update.message.text
        await send_email(data["email"], data["subject"], body)
        await update.message.reply_text("✅ Email sent successfully!")
    else:
        await update.message.reply_text("❌ Error: Data not found.")
    
    return ConversationHandler.END

def setup_bot(token: str):
    app = Application.builder().token(token).build()

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("email", email_command)],
        states={
            ASK_EMAIL: [MessageHandler(filters.TEXT & ~filters.COMMAND, ask_subject)],
            ASK_SUBJECT: [MessageHandler(filters.TEXT & ~filters.COMMAND, ask_body)],
            ASK_BODY: [MessageHandler(filters.TEXT & ~filters.COMMAND, send_email_now)],
        },
        fallbacks=[],
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(conv_handler)
    return app

