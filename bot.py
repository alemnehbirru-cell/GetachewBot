from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8392017651:AAFbUc4rwMMCCaeOWN3qBSd2QiZ9jzI12iE"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to Getachew Fikadu Vehicle Trading Bot 🚗\n\n"
        "Use /cars to see available vehicles."
    )

async def cars(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚗 Available Vehicles:\n\n"
        "1. Toyota Corolla\n"
        "2. Toyota Vitz\n"
        "3. Hyundai Tucson\n\n"
        "Contact us for price and details."
    )

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("cars", cars))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
