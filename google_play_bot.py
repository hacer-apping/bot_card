#!/usr/bin/env python3
"""
بوت البطاقات المسربة - النسخة العربية
"""

import logging
import os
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
    validate_card,
    get_available_countries,
    get_total_bins,
    get_usage_tips,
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
    tips_text = "\n".join(["  • " + t for t in tips["tips"]])

    type_ar = "ائتمان" if card["type"] == "Credit" else "خصم"

    msg = ""
    msg += "╔══════════════════════════╗\n"
    msg += "║   💳 بطاقة مسربة - معلومات   ║\n"
    msg += "╚══════════════════════════╝\n\n"
    msg += "📌 **رقم البطاقة:**\n"
    msg += "`" + card["formatted"] + "`\n\n"
    msg += "👤 **صاحب البطاقة:** " + card["holder_name"] + "\n"
    msg += "📅 **تاريخ الانتهاء:** " + card["expiry_month"] + "/" + card["expiry_year"] + "\n"
    msg += "🔐 **رمز الأمان CVV:** `" + card["cvv"] + "`\n"
    msg += "📮 **الرمز البريدي:** `" + card["zip_code"] + "`\n\n"
    msg += "─────────────────────\n"
    msg += "🏦 **البنك:** " + card["bank"] + "\n"
    msg += "🌍 **الدولة:** " + card["country"] + "\n"
    msg += "💳 **النوع:** " + card["brand"] + " (" + type_ar + ")\n"
    msg += "🔢 **BIN:** `" + card["bin"] + "`\n"
    msg += "✅ **التحقق:** صالح\n\n"
    msg += "─────────────────────\n"
    msg += "🔓 **مصدر التسريب:** " + card["leak_source"] + "\n"
    msg += "📅 **تاريخ التسريب:** " + card["leak_date"] + "\n"
    msg += "📍 **الموقع:** " + card["leak_location"] + "\n\n"
    msg += "─────────────────────\n"
    msg += "💡 **نصائح الاستخدام:**\n"
    msg += "🌐 منصات مقترحة: " + platforms + "\n"
    msg += tips_text + "\n\n"
    msg += "─────────────────────\n"
    msg += "📱 **كيفية الإضافة في Google Play:**\n"
    msg += "1️⃣ افتح Google Play\n"
    msg += "2️⃣ اذهب إلى الحساب > المدفوعات والاشتراكات\n"
    msg += "3️⃣ أضف طريقة دفع\n"
    msg += "4️⃣ أدخل بيانات البطاقة أعلاه\n"
    msg += "5️⃣ احفظ\n"

    return msg


def format_validation(result):
    """تنسيق نتيجة الفحص"""
    status = "✅ صالحة" if result["is_valid"] else "❌ غير صالحة"
    
    msg = ""
    msg += "🔍 **نتيجة فحص البطاقة:**\n\n"
    msg += "📌 الرقم: `" + result["formatted"] + "`\n"
    msg += "📊 الحالة: " + status + "\n"
    msg += "💳 النوع: " + result["brand"] + "\n"
    msg += "🏦 البنك: " + result["bank"] + "\n"
    msg += "🌍 الدولة: " + result["country"] + "\n"
    msg += "🔢 BIN: `" + result["bin"] + "`\n"
    msg += "📏 الطول: " + str(result["length"]) + " رقم\n"

    return msg


# ═══════════════════════════════════════════════════════════════
# 🏠 الأوامر والأزرار
# ═══════════════════════════════════════════════════════════════

async def cmd_start(update, context):
    """أمر البداية"""
    bot_stats["users"].add(update.effective_user.id)

    countries = get_available_countries()
    total_bins = get_total_bins()

    msg = ""
    msg += "👋 أهلاً " + update.effective_user.first_name + "!\n\n"
    msg += "🤖 أنا بوت البحث عن البطاقات المسربة\n"
    msg += "💳 فيزا + ماستركارد + بنوك عالمية\n\n"
    msg += "📊 **إحصائيات:**\n"
    msg += "• إجمالي BINs: " + str(total_bins) + "\n"
    msg += "• الدول المتاحة: " + str(len(countries)) + "\n"
    msg += "• البطاقات المقدمة: " + str(bot_stats["cards_given"]) + "\n\n"
    msg += "🎯 **اختر من القائمة أدناه:**\n"

    keyboard = [
        [
            InlineKeyboardButton("💳 بطاقة VISA", callback_data="search_visa"),
            InlineKeyboardButton("💳 بطاقة MASTERCARD", callback_data="search_master"),
        ],
        [
            InlineKeyboardButton("🎲 بطاقة عشوائية", callback_data="search_random"),
            InlineKeyboardButton("🌍 بحث حسب الدولة", callback_data="show_countries"),
        ],
        [
            InlineKeyboardButton("🔍 فحص بطاقة", callback_data="check_prompt"),
            InlineKeyboardButton("📊 الإحصائيات", callback_data="show_stats"),
        ],
        [
            InlineKeyboardButton("❓ المساعدة", callback_data="show_help"),
        ],
    ]

    await update.message.reply_text(
        msg,
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def send_home(query, context):
    """إرسال القائمة الرئيسية"""
    countries = get_available_countries()
    total_bins = get_total_bins()

    msg = ""
    msg += "🏠 **القائمة الرئيسية**\n\n"
    msg += "📊 **إحصائيات:**\n"
    msg += "• إجمالي BINs: " + str(total_bins) + "\n"
    msg += "• الدول المتاحة: " + str(len(countries)) + "\n"
    msg += "• البطاقات المقدمة: " + str(bot_stats["cards_given"]) + "\n\n"
    msg += "🎯 **اختر من القائمة أدناه:**\n"

    keyboard = [
        [
            InlineKeyboardButton("💳 بطاقة VISA", callback_data="search_visa"),
            InlineKeyboardButton("💳 بطاقة MASTERCARD", callback_data="search_master"),
        ],
        [
            InlineKeyboardButton("🎲 بطاقة عشوائية", callback_data="search_random"),
            InlineKeyboardButton("🌍 بحث حسب الدولة", callback_data="show_countries"),
        ],
        [
            InlineKeyboardButton("🔍 فحص بطاقة", callback_data="check_prompt"),
            InlineKeyboardButton("📊 الإحصائيات", callback_data="show_stats"),
        ],
        [
            InlineKeyboardButton("❓ المساعدة", callback_data="show_help"),
        ],
    ]

    await query.edit_message_text(
        msg,
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def send_card_edit(query, card, label="عشوائية"):
    """إرسال بطاقة مع أزرار"""
    bot_stats["cards_given"] += 1
    msg = format_card(card)

    keyboard = [
        [
            InlineKeyboardButton("🔄 بطاقة أخرى", callback_data="search_random"),
            InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="cmd_home"),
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
        await update.message.reply_text("❌ لم يتم العثور على بطاقات")
        return

    bot_stats["cards_given"] += 1
    msg = format_card(card)

    keyboard = [
        [
            InlineKeyboardButton("🔄 بطاقة أخرى", callback_data="search_random"),
            InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="cmd_home"),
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
        await update.message.reply_text("❌ لم يتم العثور على بطاقات VISA")
        return

    bot_stats["cards_given"] += 1
    msg = format_card(card)

    keyboard = [
        [
            InlineKeyboardButton("🔄 بطاقة VISA أخرى", callback_data="search_visa"),
            InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="cmd_home"),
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
        await update.message.reply_text("❌ لم يتم العثور على بطاقات MASTERCARD")
        return

    bot_stats["cards_given"] += 1
    msg = format_card(card)

    keyboard = [
        [
            InlineKeyboardButton("🔄 بطاقة MC أخرى", callback_data="search_master"),
            InlineKeyboardButton("🏠 القائمة
