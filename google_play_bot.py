#!/usr/bin/env python3
"""
Google Play Card Bot - Final
بوت تيليجرام للبحث عن بطاقات مسربة
"""

import logging
import os
import random
from datetime import datetime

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

    await update.message.reply