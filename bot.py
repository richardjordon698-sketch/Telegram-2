import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("8761255230:AAEMUccZ4htDMCjeuJ7G8L2Q_qgGAbQxdNk")

user_state = {}
user_data = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["Cancel Order", "Refund Status", "Contact Support"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    await update.message.reply_text(
        "👋 Welcome to Customer Support\n\nHow can we help you today?",
        reply_markup=reply_markup
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.chat_id
    text = update.message.text

    if user_id not in user_state:
        user_state[user_id] = "menu"
        user_data[user_id] = {}

    if text == "Cancel Order":
        user_state[user_id] = "cancel_order_id"
        await update.message.reply_text("📝 Enter your Order ID:")

    elif user_state[user_id] == "cancel_order_id":
        user_data[user_id]["order_id"] = text
        user_state[user_id] = "cancel_name"
        await update.message.reply_text("Enter your Full Name:")

    elif user_state[user_id] == "cancel_name":
        user_data[user_id]["name"] = text
        user_state[user_id] = "cancel_email"
        await update.message.reply_text("Enter your Email:")

    elif user_state[user_id] == "cancel_email":
        user_data[user_id]["email"] = text
        user_state[user_id] = "cancel_reason"
        await update.message.reply_text("Reason for Cancellation:")

    elif user_state[user_id] == "cancel_reason":
        user_data[user_id]["reason"] = text
        await update.message.reply_text("✅ Cancellation received! Now refund details.")

        user_state[user_id] = "refund_payment"
        await update.message.reply_text("💳 Payment Method (UPI/Bank/Card):")

    elif user_state[user_id] == "refund_payment":
        user_data[user_id]["payment_method"] = text
        user_state[user_id] = "refund_details"
        await update.message.reply_text("Enter Refund Details:")

    elif user_state[user_id] == "refund_details":
        user_data[user_id]["refund_details"] = text
        user_state[user_id] = "refund_amount"
        await update.message.reply_text("Enter Amount:")

    elif user_state[user_id] == "refund_amount":
        user_data[user_id]["amount"] = text

        await update.message.reply_text(
            f"""✅ Refund Submitted!

Order ID: {user_data[user_id]['order_id']}
Name: {user_data[user_id]['name']}
Amount: {user_data[user_id]['amount']}

⏳ Processing..."""
        )

        user_state[user_id] = "menu"

    else:
        await update.message.reply_text("Please choose from menu.")

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()