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
    Application, CommandHandler, MessageHandler,
    CallbackQueryHandler, ContextTypes, filters,
)

from card_engine import (
    get_random_card, validate_card,
    get_available_countries, get_total_bins, get_usage_tips,
)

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


def format_card(card):
    """تنسيق البطاقة"""
    tips = get_usage_tips(card["country"])
    platforms = " | ".join(tips["platforms"][:4])
    tips_text = "\n".join(["  • " + t for t in tips["tips"]])
    type_ar = "ائتمان" if card["type"] == "Credit" else "خصم"

    msg = "╔══════════════════════════╗\n"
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

    msg = "🔍 **نتيجة فحص البطاقة:**\n\n"
    msg += "📌 الرقم: `" + result["formatted"] + "`\n"
    msg += "📊 الحالة: " + status + "\n"
    msg += "💳 النوع: " + result["brand"] + "\n"
    msg += "🏦 البنك: " + result["bank"] + "\n"
    msg += "🌍 الدولة: " + result["country"] + "\n"
    msg += "🔢 BIN: `" + result["bin"] + "`\n"
    msg += "📏 الطول: " + str(result["length"]) + " رقم\n"

    return msg


def main_menu_keyboard():
    """لوحة أزرار القائمة الرئيسية"""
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
    return InlineKeyboardMarkup(keyboard)


def main_menu_text():
    """نص القائمة الرئيسية"""
    countries = get_available_countries()
    total_bins = get_total_bins()

    msg = "👋 أهلاً بك!\n\n"
    msg += "🤖 بوت البحث عن البطاقات المسربة\n"
    msg += "💳 فيزا + ماستركارد + بنوك عالمية\n\n"
    msg += "📊 **إحصائيات:**\n"
    msg += "• إجمالي BINs: " + str(total_bins) + "\n"
    msg += "• الدول المتاحة: " + str(len(countries)) + "\n"
    msg += "• البطاقات المقدمة: " + str(bot_stats["cards_given"]) + "\n\n"
    msg += "🎯 **اختر من القائمة أدناه:**"

    return msg


async def cmd_start(update, context):
    """أمر البداية"""
    bot_stats["users"].add(update.effective_user.id)

    await update.message.reply_text(
        main_menu_text(),
        parse_mode="Markdown",
        reply_markup=main_menu_keyboard(),
    )


async def send_home(query):
    """إرسال القائمة الرئيسية"""
    await query.edit_message_text(
        main_menu_text(),
        parse_mode="Markdown",
        reply_markup=main_menu_keyboard(),
    )


async def send_card(query, card):
    """إرسال بطاقة مع أزرار"""
    bot_stats["cards_given"] += 1
    msg = format_card(card)

    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🔄 بطاقة أخرى", callback_data="search_random"),
            InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="cmd_home"),
        ],
    ])

    await query.edit_message_text(
        msg, parse_mode="Markdown", reply_markup=keyboard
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

    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🔄 بطاقة أخرى", callback_data="search_random"),
            InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="cmd_home"),
        ],
    ])

    await update.message.reply_text(
        msg, parse_mode="Markdown", reply_markup=keyboard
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

    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🔄 بطاقة VISA أخرى", callback_data="search_visa"),
            InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="cmd_home"),
        ],
    ])

    await update.message.reply_text(
        msg, parse_mode="Markdown", reply_markup=keyboard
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

    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🔄 بطاقة MC أخرى", callback_data="search_master"),
            InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="cmd_home"),
        ],
    ])

    await update.message.reply_text(
        msg, parse_mode="Markdown", reply_markup=keyboard
    )


async def cmd_find(update, context):
    """بحث حسب الدولة"""
    bot_stats["users"].add(update.effective_user.id)
    countries = get_available_countries()

    flags = {
        "USA": "🇺🇸", "UK": "🇬🇧", "France": "🇫🇷",
        "Germany": "🇩🇪", "Egypt": "🇪🇬", "Saudi": "🇸🇦",
        "UAE": "🇦🇪", "Canada": "🇨🇦",
    }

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

    buttons.append([InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="cmd_home")])

    await update.message.reply_text(
        "🌍 اختر الدولة:",
        reply_markup=InlineKeyboardMarkup(buttons),
    )


async def cmd_check(update, context):
    """فحص بطاقة"""
    bot_stats["users"].add(update.effective_user.id)

    if not context.args:
        await update.message.reply_text("📝 استخدم الأمر:\n/check 4111111111111111")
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

    msg = "📊 **إحصائيات البوت:**\n\n"
    msg += "🔢 إجمالي BINs: " + str(total_bins) + "\n"
    msg += "🌍 الدول: " + str(len(countries)) + "\n"
    msg += "💳 البطاقات المقدمة: " + str(bot_stats["cards_given"]) + "\n"
    msg += "🔍 البطاقات المفحوصة: " + str(bot_stats["cards_checked"]) + "\n"
    msg += "👥 المستخدمين: " + str(len(bot_stats["users"])) + "\n"
    msg += "⏰ وقت التشغيل: " + str(uptime) + "\n\n"
    msg += "**الدول المتاحة:**\n"
    for c in countries:
        msg += "• " + c + "\n"

    await update.message.reply_text(msg, parse_mode="Markdown")


async def cmd_help(update, context):
    """المساعدة"""
    bot_stats["users"].add(update.effective_user.id)

    msg = "❓ **المساعدة:**\n\n"
    msg += "/search - بطاقة عشوائية\n"
    msg += "/visa - بطاقة VISA\n"
    msg += "/master - بطاقة MASTERCARD\n"
    msg += "/find - بحث حسب الدولة\n"
    msg += "/check [رقم] - فحص بطاقة\n"
    msg += "/stats - الإحصائيات\n"
    msg += "/help - هذه المساعدة\n"

    await update.message.reply_text(msg, parse_mode="Markdown")


async def handle_button(update, context):
    """معالجة الأزرار"""
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "cmd_home":
        await send_home(query)
        return

    if data == "search_random":
        card = get_random_card()
        if card:
            await send_card(query, card)
        return

    if data == "search_visa":
        card = get_random_card(brand="VISA")
        if card:
            await send_card(query, card)
        return

    if data == "search_master":
        card = get_random_card(brand="MASTERCARD")
        if card:
            await send_card(query, card)
        return

    if data.startswith("search_country_"):
        country = data.replace("search_country_", "")
        card = get_random_card(country=country)
        if card:
            bot_stats["cards_given"] += 1
            msg = format_card(card)
            keyboard = InlineKeyboardMarkup([
                [
                    InlineKeyboardButton("🔄 بطاقة أخرى", callback_data="search_country_" + country),
                    InlineKeyboardButton("🌍 الدول", callback_data="show_countries"),
                    InlineKeyboardButton("🏠 الرئيسية", callback_data="cmd_home"),
                ],
            ])
            await query.edit_message_text(msg, parse_mode="Markdown", reply_markup=keyboard)
        return

    if data == "show_countries":
        countries = get_available_countries()
        flags = {
            "USA": "🇺🇸", "UK": "🇬🇧", "France": "🇫🇷",
            "Germany": "🇩🇪", "Egypt": "🇪🇬", "Saudi": "🇸🇦",
            "UAE": "🇦🇪", "Canada": "🇨🇦",
        }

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

        buttons.append([InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="cmd_home")])

        await query.edit_message_text(
            "🌍 اختر الدولة:",
            reply_markup=InlineKeyboardMarkup(buttons),
        )
        return

    if data == "show_stats":
        countries = get_available_countries()
        total_bins = get_total_bins()
        uptime = datetime.now() - bot_stats["start_time"]

        msg = "📊 **إحصائيات البوت:**\n\n"
        msg += "🔢 إجمالي BINs: " + str(total_bins) + "\n"
        msg += "🌍 الدول: " + str(len(countries)) + "\n"
        msg += "💳 البطاقات المقدمة: " + str(bot_stats["cards_given"]) + "\n"
        msg += "🔍 البطاقات المفحوصة: " + str(bot_stats["cards_checked"]) + "\n"
        msg += "👥 المستخدمين: " + str(len(bot_stats["users"])) + "\n"
        msg += "⏰ وقت التشغيل: " + str(uptime) + "\n\n"
        msg += "**الدول المتاحة:**\n"
        for c in countries:
            msg += "• " + c + "\n"

        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="cmd_home")],
        ])

        await query.edit_message_text(msg, parse_mode="Markdown", reply_markup=keyboard)
        return

    if data == "check_prompt":
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="cmd_home")],
        ])
        await query.edit_message_text(
            "📝 أرسل لي رقم البطاقة للفحص:\nمثال: /check 4111111111111111",
            reply_markup=keyboard,
        )
        return

    if data == "show_help":
        msg = "❓ **المساعدة:**\n\n"
        msg += "/search - بطاقة عشوائية\n"
        msg += "/visa - بطاقة VISA\n"
        msg += "/master - بطاقة MASTERCARD\n"
        msg += "/find - بحث حسب الدولة\n"
        msg += "/check [رقم] - فحص بطاقة\n"
        msg += "/stats - الإحصائيات\n"
        msg += "/help - هذه المساعدة\n"

        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="cmd_home")],
        ])

        await query.edit_message_text(msg, parse_mode="Markdown", reply_markup=keyboard)
        return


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
        await update.message.reply_text("📝 أرسل رقم بطاقة أو استخدم /help")


def main():
    """تشغيل البوت"""
    if not TOKEN:
        logger.error("BOT_TOKEN غير موجود!")
        return

    application = Application.builder().token(TOKEN).build()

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

    logger.info("🚀 تم تشغيل خادم Flask على المنفذ " + str(port))
    logger.info("🤖 بدء تشغيل البوت...")

    application.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
