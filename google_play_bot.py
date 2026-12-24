import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.environ.get("BOT_TOKEN", "")
logging.basicConfig(level=logging.INFO)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎮 Google Play", callback_data="google_play")],
        [InlineKeyboardButton("💳 بطاقات", callback_data="cards")],
        [InlineKeyboardButton("🔍 فحص BIN", callback_data="check_bin")],
        [InlineKeyboardButton("⚙️ الإعدادات", callback_data="settings")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "أهلاً بك! 👋\nاختر خدمة:",
        reply_markup=reply_markup
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "google_play":
        keyboard = [[InlineKeyboardButton("⬅️ رجوع", callback_data="back")]]
        await query.edit_message_text(
            "🎮 بطاقات Google Play\nاختر الدولة:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif query.data == "cards":
        keyboard = [[InlineKeyboardButton("⬅️ رجوع", callback_data="back")]]
        await query.edit_message_text(
            "💳 بطاقات ائتمانية\nاختر النوع:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif query.data == "check_bin":
        keyboard = [[InlineKeyboardButton("⬅️ رجوع", callback_data="back")]]
        await query.edit_message_text(
            "🔍 أرسل رقم بطاقة للتحقق من BIN:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif query.data == "settings":
        keyboard = [[InlineKeyboardButton("⬅️ رجوع", callback_data="back")]]
        await query.edit_message_text(
            "⚙️ الإعدادات",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif query.data == "back":
        keyboard = [
            [InlineKeyboardButton("🎮 Google Play", callback_data="google_play")],
            [InlineKeyboardButton("💳 بطاقات", callback_data="cards")],
            [InlineKeyboardButton("🔍 فحص BIN", callback_data="check_bin")],
            [InlineKeyboardButton("⚙️ الإعدادات", callback_data="settings")]
        ]
        await query.edit_message_text(
            "أهلاً بك! 👋\nاختر خدمة:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )


def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.run_polling()


if __name__ == "__main__":
    main()
