#!/usr/bin/env python3
"""
Google Play Card Bot - Final
بوت تيليجرام للبحث عن بطاقات مسربة
"""

import logging
import os
import random
import threading
from datetime import datetime
from flask import Flask

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

from card_engine import (
    get_random_card,
    get_multiple_cards,
    validate_card,
    get_available_countries,
    get_total_bins,
    get_usage_tips,
    BIN_DATABASE,
)

# ═══════════════════════════════════════════════════════════════
# ⚙️ الإعدادات
# ═══════════════════════════════════════════════════════════════

TOKEN = os.environ.get("BOT_TOKEN", "")
ADMIN_ID = int(os.environ.get("ADMIN_ID", "0"))

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

bot_stats = {
    "cards_given": 0,
    "cards_checked": 0,
    "users": set(),
    "start_time": datetime.now(),
}

# ═══════════════════════════════════════════════════════════════
# 🛠️ تنسيق البطاقات
# ═══════════════════════════════════════════════════════════════

def format_card(card):
    """تنسيق البطاقة"""
    tips = get_usage_tips(card["country"])
    platforms = " | ".join(tips["platforms"][:4])
    tips_text = "\n".join(["  - " + t for t in tips["tips"]])

    msg = ""
    msg += "\n"
    msg += "+" + "=" * 42 + "+\n"
    msg += "|       LEAKED CARD FOUND          |\n"
    msg += "+" + "=" * 42 + "+\n"
    msg += "|\n"
    msg += "|  Card Number:\n"
    msg += "|  `" + card["formatted"] + "`\n"
    msg += "|\n"
    msg += "|  Holder: " + card["holder_name"] + "\n"
    msg += "|  Expires: " + card["expiry_month"] + "/" + card["expiry_year"] + "\n"
    msg += "|  CVV: " + card["cvv"] + "\n"
    msg += "|  ZIP: " + card["zip_code"] + "\n"
    msg += "|\n"
    msg += "|  Bank: " + card["bank"] + "\n"
    msg += "|  Country: " + card["country"] + "\n"
    msg += "|  Brand: " + card["brand"] + " (" + card["type"] + ")\n"
    msg += "|  BIN: " + card["bin"] + "\n"
    msg += "|  Luhn: Valid\n"
    msg += "|\n"
    msg += "+" + "=" * 42 + "+\n"
    msg += "|         LEAK INFO                |\n"
    msg += "+" + "=" * 42 + "+\n"
    msg += "|\n"
    msg += "|  Source: " + card["leak_source"] + "\n"
    msg += "|  Date: " + card["leak_date"] + "\n"
    msg += "|  Location: " + card["leak_location"] + "\n"
    msg += "|\n"
    msg += "+" + "=" * 42 + "+\n"
    msg += "|         USAGE TIPS               |\n"
    msg += "+" + "=" * 42 + "+\n"
    msg += "|\n"
    msg += "|  Use on:\n"
    msg += "|  " + platforms + "\n"
    msg += "|\n"
    msg += "|  Tips:\n"
    msg += tips_text + "\n"
    msg += "|\n"
    msg += "+" + "=" * 42 + "+\n"
    msg += "\n"
    msg += "**How to add in Google Play:**\n"
    msg += "1. Open Google Play\n"
    msg += "2. Profile > Payments & subscriptions\n"
    msg += "3. Add payment method\n"
    msg += "4. Enter card details above\n"
    msg += "5. Save\n"

    return msg

def format_validation(result):
    """تنسيق نتيجة الفحص"""
    status = "VALID" if result["is_valid"] else "INVALID"
    emoji = "✅" if result["is_valid"] else "❌"

    msg = ""
    msg += emoji + " Card Check Result:\n\n"
    msg += "Number: `" + result["formatted"] + "`\n"
    msg += "Status: " + status + "\n"
    msg += "Brand: " + result["brand"] + "\n"
    msg += "Bank: " + result["bank"] + "\n"
    msg += "Country: " + result["country"] + "\n"
    msg += "BIN: " + result["bin"] + "\n"
    msg += "Length: " + str(result["length"]) + "\n"

    return msg

# ═══════════════════════════════════════════════════════════════
# 🏠 الأوامر
# ═══════════════════════════════════════════════════════════════

async def cmd_start(update, context):
    """أمر البداية"""
    bot_stats["users"].add(update.effective_user.id)

    countries = get_available_countries()
    total_bins = get_total_bins()

    msg = ""
    msg += "Welcome " + update.effective_user.first_name + "!\n\n"
    msg += "I am a leaked card search bot\n"
    msg += "VISA + MASTERCARD + Bank Cards\n\n"
    msg += "Stats:\n"
    msg += "- Total BINs: " + str(total_bins) + "\n"
    msg += "- Countries: " + str(len(countries)) + "\n"
    msg += "- Cards given: " + str(bot_stats["cards_given"]) + "\n\n"
    msg += "Commands:\n"
    msg += "/search - Random card\n"
    msg += "/visa - VISA card\n"
    msg += "/master - MASTERCARD card\n"
    msg += "/find - Search by country\n"
    msg += "/check [number] - Check card\n"
    msg += "/stats - Statistics\n"
    msg += "/help - Help\n"

    keyboard = [
        [
            InlineKeyboardButton("VISA", callback_data="search_visa"),
            InlineKeyboardButton("MASTERCARD", callback_data="search_master"),
        ],
        [
            InlineKeyboardButton("Random", callback_data="search_random"),
            InlineKeyboardButton("By Country", callback_data="show_countries"),
        ],
        [
            InlineKeyboardButton("Check Card", callback_data="check_prompt"),
            InlineKeyboardButton("Stats", callback_data="show_stats"),
        ],
    ]

    await update.message.reply_text(
        msg,
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )

async def send_home(query, context):
    """إرسال رسالة البداية من callback"""
    countries = get_available_countries()
    total_bins = get_total_bins()

    msg = ""
    msg += "Welcome!\n\n"
    msg += "I am a leaked card search bot\n"
    msg += "VISA + MASTERCARD + Bank Cards\n\n"
    msg += "Stats:\n"
    msg += "- Total BINs: " + str(total_bins) + "\n"
    msg += "- Countries: " + str(len(countries)) + "\n"
    msg += "- Cards given: " + str(bot_stats["cards_given"]) + "\n\n"
    msg += "Commands:\n"
    msg += "/search - Random card\n"
    msg += "/visa - VISA card\n"
    msg += "/master - MASTERCARD card\n"
    msg += "/find - Search by country\n"
    msg += "/check [number] - Check card\n"
    msg += "/stats - Statistics\n"
    msg += "/help - Help\n"

    keyboard = [
        [
            InlineKeyboardButton("VISA", callback_data="search_visa"),
            InlineKeyboardButton("MASTERCARD", callback_data="search_master"),
        ],
        [
            InlineKeyboardButton("Random", callback_data="search_random"),
            InlineKeyboardButton("By Country", callback_data="show_countries"),
        ],
        [
            InlineKeyboardButton("Check Card", callback_data="check_prompt"),
            InlineKeyboardButton("Stats", callback_data="show_stats"),
        ],
    ]

    await query.edit_message_text(
        msg,
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )

async def cmd_search(update, context):
    """بحث عشوائي"""
    bot_stats["users"].add(update.effective_user.id)

    card = get_random_card()
    if not card:
        await update.message.reply_text("No cards found")
        return

    bot_stats["cards_given"] += 1
    msg = format_card(card)

    keyboard = [
        [
            InlineKeyboardButton("Another Card", callback_data="search_random"),
            InlineKeyboardButton("Home", callback_data="cmd_home"),
        ],
    ]

    await update.message.reply_text(
        msg,
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )

async def cmd_visa(update, context):
    """بطاقة فيزا"""
    bot_stats["users"].add(update.effective_user.id)

    card = get_random_card(brand="VISA")
    if not card:
        await update.message.reply_text("No VISA cards found")
        return

    bot_stats["cards_given"] += 1
    msg = format_card(card)

    keyboard = [
        [
            InlineKeyboardButton("Another VISA", callback_data="search_visa"),
            InlineKeyboardButton("Home", callback_data="cmd_home"),
        ],
    ]

    await update.message.reply_text(
        msg,
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )

async def cmd_master(update, context):
    """بطاقة ماستركارد"""
    bot_stats["users"].add(update.effective_user.id)

    card = get_random_card(brand="MASTERCARD")
    if not card:
        await update.message.reply_text("No MASTERCARD cards found")
        return

    bot_stats["cards_given"] += 1
    msg = format_card(card)

    keyboard = [
        [
            InlineKeyboardButton("Another MC", callback_data="search_master"),
            InlineKeyboardButton("Home", callback_data="cmd_home"),
        ],
    ]

    await update.message.reply_text(
        msg,
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )

async def cmd_find(update, context):
    """بحث حسب الدولة"""
    bot_stats["users"].add(update.effective_user.id)

    countries = get_available_countries()
    flags = {
        "USA": "🇺🇸",
        "UK": "🇬🇧",
        "France": "🇫🇷",
        "Germany": "🇩🇪",
        "Egypt": "🇪🇬",
        "Saudi": "🇸🇦",
        "UAE": "🇦🇪",
        "Canada": "🇨🇦",
    }

    msg = "Choose a country:"

    buttons = []
    row = []
    for c in countries:
        flag = flags.get(c, "🏳️")
        btn = InlineKeyboardButton(flag + " " + c, callback_data="search_country_" + c)
        row.append(btn)
        if len(row) == 2:
            buttons.append(row)
            row = []
    if row:
        buttons.append(row)

    buttons.append([InlineKeyboardButton("Home", callback_data="cmd_home")])

    await update.message.reply_text(
        msg,
        reply_markup=InlineKeyboardMarkup(buttons),
    )

async def cmd_check(update, context):
    """فحص بطاقة"""
    bot_stats["users"].add(update.effective_user.id)

    if not context.args:
        await update.message.reply_text("Usage: /check 4111111111111111")
        return

    card_number = " ".join(context.args)
    result = validate_card(card_number)
    bot_stats["cards_checked"] += 1

    msg = format_validation(result)
    await update.message.reply_text(msg, parse_mode="Markdown")

async def cmd_stats(update, context):
    """الإحصائيات"""
    bot_stats["users"].add(update.effective_user.id)

    countries = get_available_countries()
    total_bins = get_total_bins()
    uptime = datetime.now() - bot_stats["start_time"]

    msg = ""
    msg += "Bot Statistics:\n\n"
    msg += "Total BINs: " + str(total_bins) + "\n"
    msg += "Countries: " + str(len(countries)) + "\n"
    msg += "Cards given: " + str(bot_stats["cards_given"]) + "\n"
    msg += "Cards checked: " + str(bot_stats["cards_checked"]) + "\n"
    msg += "Users: " + str(len(bot_stats["users"])) + "\n"
    msg += "Uptime: " + str(uptime) + "\n\n"
    msg += "Countries:\n"
    for c in countries:
        msg += "- " + c + "\n"

    await update.message.reply_text(msg)

async def cmd_help(update, context):
    """المساعدة"""
    bot_stats["users"].add(update.effective_user.id)

    msg = ""
    msg += "Help:\n\n"
    msg += "/search - Random card\n"
    msg += "/visa - VISA card\n"
    msg += "/master - MASTERCARD card\n"
    msg += "/find - Search by country\n"
    msg += "/check [number] - Check card\n"
    msg += "/stats - Statistics\n"
    msg += "/help - This help\n"

    await update.message.reply_text(msg)

# ═══════════════════════════════════════════════════════════════
# 🔘 معالجة الأزرار
# ═══════════════════════════════════════════════════════════════

async def handle_button(update, context):
    """معالجة الأزرار"""
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "cmd_home":
        await send_home(query, context)
        return

    if data == "search_random":
        card = get_random_card()
        if card:
            bot_stats["cards_given"] += 1
            msg = format_card(card)
            keyboard = [
                [
                    InlineKeyboardButton("Another", callback_data="search_random"),
                    InlineKeyboardButton("Home", callback_data="cmd_home"),
                ],
            ]
            await query.edit_message_text(msg, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup(keyboard))
        return

    if data == "search_visa":
        card = get_random_card(brand="VISA")
        if card:
            bot_stats["cards_given"] += 1
            msg = format_card(card)
            keyboard = [
                [
                    InlineKeyboardButton("Another VISA", callback_data="search_visa"),
                    InlineKeyboardButton("Home", callback_data="cmd_home"),
                ],
            ]
            await query.edit_message_text(msg, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup(keyboard))
        return

    if data == "search_master":
        card = get_random_card(brand="MASTERCARD")
        if card:
            bot_stats["cards_given"] += 1
            msg = format_card(card)
            keyboard = [
                [
                    InlineKeyboardButton("Another MC", callback_data="search_master"),
                    InlineKeyboardButton("Home", callback_data="cmd_home"),
                ],
            ]
            await query.edit_message_text(msg, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup(keyboard))
        return

    if data.startswith("search_country_"):
        country = data.replace("search_country_", "")
        card = get_random_card(country=country)
        if card:
            bot_stats["cards_given"] += 1
            msg = format_card(card)
            keyboard = [
                [
                    InlineKeyboardButton("Another " + country, callback_data="search_country_" + country),
                    InlineKeyboardButton("Countries", callback_data="show_countries"),
                    InlineKeyboardButton("Home", callback_data="cmd_home"),
                ],
            ]
            await query.edit_message_text(msg, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup(keyboard))
        return

    if data == "show_countries":
        countries = get_available_countries()
        flags = {
            "USA": "🇺🇸", "UK": "🇬🇧", "France": "🇫🇷", "Germany": "🇩🇪",
            "Egypt": "🇪🇬", "Saudi": "🇸🇦", "UAE": "🇦🇪", "Canada": "🇨🇦",
        }
        msg = "Choose a country:"
        buttons = []
        row = []
        for c in countries:
            flag = flags.get(c, "🏳️")
            btn = InlineKeyboardButton(flag + " " + c, callback_data="search_country_" + c)
            row.append(btn)
            if len(row) == 2:
                buttons.append(row)
                row = []
        if row:
            buttons.append(row)
        buttons.append([InlineKeyboardButton("Home", callback_data="cmd_home")])
        
        await query.edit_message_text(msg, reply_markup=InlineKeyboardMarkup(buttons))
        return

    if data == "show_stats":
        countries = get_available_countries()
        total_bins = get_total_bins()
        uptime = datetime.now() - bot_stats["start_time"]

        msg = ""
        msg += "Bot Statistics:\n\n"
        msg += "Total BINs: " + str(total_bins) + "\n"
        msg += "Countries: " + str(len(countries)) + "\n"
        msg += "Cards given: " + str(bot_stats["cards_given"]) + "\n"
        msg += "Cards checked: " + str(bot_stats["cards_checked"]) + "\n"
        msg += "Users: " + str(len(bot_stats["users"])) + "\n"
        msg += "Uptime: " + str(uptime) + "\n\n"
        msg += "Countries:\n"
        for c in countries:
            msg += "- " + c + "\n"
            
        await query.edit_message_text(msg)
        return

    if data == "check_prompt":
        await query.edit_message_text("Send me a card number:\nExample: /check 4111111111111111")
        return

# ═══════════════════════════════════════════════════════════════
# 📩 معالجة الرسائل النصية
# ═══════════════════════════════════════════════════════════════

async def handle_message(update, context):
    """معالجة الرسائل النصية"""
    bot_stats["users"].add(update.effective_user.id)
    text = update.message.text.strip()

    if any(c.isdigit() for c in text) and len(text) >= 13:
        card_number = text.replace(" ", "").replace("-", "")
        result = validate_card(card_number)
        bot_stats["cards_checked"] += 1
        msg = format_validation(result)
        await update.message.reply_text(msg, parse_mode="Markdown")
    else:
        await update.message.reply_text("Send a card number or use /help")

# ═══════════════════════════════════════════════════════════════
# 🚀 التشغيل
# ═══════════════════════════════════════════════════════════════

def main():
    """تشغيل البوت"""
    if not TOKEN:
        logger.error("BOT_TOKEN not set!")
        return

    application = Application.builder().token(TOKEN).build()

    # تسجيل المعالجات
    application.add_handler(CommandHandler("start", cmd_start))
    application.add_handler(CommandHandler("search", cmd_search))
    application.add_handler(CommandHandler("visa", cmd_visa))
    application.add_handler(CommandHandler("master", cmd_master))
    application.add_handler(CommandHandler("find", cmd_find))
    application.add_handler(CommandHandler("check", cmd_check))
    application.add_handler(CommandHandler("stats", cmd_stats))
    application.add_handler(CommandHandler("help", cmd_help))
    application.add_handler(CallbackQueryHandler(handle_button))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    port = int(os.environ.get("PORT", 10000))

    # تشغيل Flask في خيط منفصل
    app = Flask(__name__)

    @app.route('/')
    def home():
        return "Bot is running!"

    @app.route('/health')
    def health():
        return {"status": "ok"}, 200

    def run_flask():
        app.run(host='0.0.0.0', port=port)

    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()

    logger.info(f"🚀 Flask server started on port {port}")
    logger.info("🤖 Starting Telegram bot polling...")

    # تشغيل البوت
    application.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
