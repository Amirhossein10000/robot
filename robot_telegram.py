from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes, CallbackQueryHandler
import logging
from token_and_API_key import KEY_BOT
from request_API import get_crypto_data

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logging.getLogger("httpx").setLevel(logging.WARNING)

logger = logging.getLogger(__name__)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = """Hello 👋\nWelcome to the Cryptocurrency Bot!\nWith this bot, you can check the latest prices of the top 10 cryptocurrencies.\nTo see the list of coins, use the /list command or click the Show Coins button.\n💡 Note: Prices are approximate and may slightly differ from exchange rates."""
    await update.effective_chat.send_message(f"{update.effective_user.first_name} {text}")

async def list(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:    
        result = get_crypto_data()
        Bitcoin, Ethereum, XRP, Tether, BNB, Solana, USDC, Dogecoin, TRON, Cardano = str(result[0]), str(result[1]), str(result[2]), str(result[3]), str(result[4]), str(result[5]), str(result[6]), str(result[7]), str(result[8]), str(result[9]) 
        keys = [
            [InlineKeyboardButton('Bitcoin', callback_data=Bitcoin), InlineKeyboardButton('Ethereum', callback_data=Ethereum)],
            [InlineKeyboardButton('XRP', callback_data=XRP), InlineKeyboardButton('Tether', callback_data=Tether)],
            [InlineKeyboardButton('BNB', callback_data=BNB), InlineKeyboardButton('Solana', callback_data=Solana)],
            [InlineKeyboardButton('USDC', callback_data=USDC), InlineKeyboardButton('Dogecoin', callback_data=Dogecoin)],
            [InlineKeyboardButton('TRON', callback_data=TRON), InlineKeyboardButton('Cardano', callback_data=Cardano)]
        ]
        markup = InlineKeyboardMarkup(keys)
        text = """list Digital currency.\n1-Bitcoin\n2-Ethereum\n3-XRP\n4-Tether\n5-BNB\n6-Solana\n7-USDC\n8-Dogecoin\n9-TRON\n10-Cardano"""
        await update.message.reply_text(f"{update.effective_user.first_name} {text}", reply_markup=markup)
    except Exception as e:
         await update.effective_chat.send_message(f"⚠️ Error fetching data: {e}")

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    quray = update.callback_query
    await quray.answer()
    await quray.edit_message_text(text=f"price {quray.data}")


def main():
    app = Application.builder().token(KEY_BOT).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(CommandHandler("list", list))

    app.run_polling()

if __name__ == "__main__":
    
    main()       