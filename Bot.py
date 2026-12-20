import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# Replace with your actual Telegram Bot Token from BotFather
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Sends a welcome message with inline buttons when the command /start is issued."""
    user = update.effective_user
    welcome_text = (
        f"Welcome to F2F Currency Exchanger, {user.first_name}! 🤝\n\n"
        "Your trusted, secure, and decentralized companion for Face-to-Face (P2F) "
        "peer-to-peer cash and cryptocurrency exchanges.\n\n"
        "✨ **Key Features:**\n"
        "• **Location-Based Matching:** Find verified exchange partners within your preferred distance radius.\n"
        "• **Secure & Private:** Direct peer-to-peer transactions with no unnecessary intermediaries.\n"
        "• **Flexible Assets:** Trade cash for popular cryptocurrencies and fiat safely.\n"
        "• **Transparent Rates:** Real-time market rates with clear terms set by verified participants.\n\n"
        "Choose an option below to get started:"
    )

    keyboard = [
        [InlineKeyboardButton("🔍 Find Offers", callback_data="find_offers")],
        [InlineKeyboardButton("📝 Create Offer", callback_data="create_offer")],
        [InlineKeyboardButton("ℹ️ About", callback_data="about"), InlineKeyboardButton("📞 Support", callback_data="support")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(welcome_text, parse_mode="Markdown", reply_markup=reply_markup)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles button clicks from the inline keyboard."""
    query = update.callback_query
    await query.answer()

    if query.data == "find_offers":
        await query.edit_message_text(
            text="📍 **Find Local Offers:**\n"
                 "Please share your location or specify your city/radius to find verified exchange partners nearby.",
            parse_mode="Markdown"
        )
    elif query.data == "create_offer":
        await query.edit_message_text(
            text="📝 **Create Exchange Offer:**\n"
                 "Select whether you want to Buy or Sell, choose your currency/crypto, and set your exchange rate.",
            parse_mode="Markdown"
        )
    elif query.data == "about":
        await query.edit_message_text(
            text="Welcome to P2F Cash & Crypto Exchanger! 🤝\n"
                 "Your trusted, secure, and decentralized companion for Face-to-Face (P2F) peer-to-peer cash and cryptocurrency exchanges.\n\n"
                 "Get started today and trade securely in your neighborhood!",
            parse_mode="Markdown"
        )
    elif query.data == "support":
        await query.edit_message_text(
            text="📞 **Support & Safety:**\n"
                 "For assistance or reporting issues, please contact our support team @F2FSupport.\n"
                 "Always meet in safe public locations for your face-to-face exchanges!",
            parse_mode="Markdown"
        )

def main() -> None:
    """Start the bot."""
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))

    # Run the bot until the user presses Ctrl-C
    logger.info("Starting F2F Currency Exchanger Bot...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
