#!/usr/bin/env python3
"""
Google Play Card Bot - Final
بوت تيليجرام للبحث عن بطاقات مسربة
فيزا + ماستركارد + بنكية
يعمل على Render 24/7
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
    LEAK_SOURCES,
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


def format_card(card: dict) -> str:
    """تنسيق البطاقة مع كل المعلومات والنصائح"""
    tips = get_usage_tips(card["country"])
    platforms = " • ".join(tips["platforms"])
    tips_lines = "\n".join([f"  ▸ {t}" for t in tips["tips"]])

    return f"""
╔═══════════════════════════════════════════╗
║         💳 LEAKED CARD FOUND