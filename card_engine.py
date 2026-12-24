#!/usr/bin/env python3
"""
Card Engine - محرك البطاقات
قاعدة بيانات BINs حقيقية + توليد بطاقات + نصائح استخدام
"""

import random
import re
from datetime import datetime


# ═══════════════════════════════════════════════════════════════
# 🗄️ قاعدة بيانات BINs الحقيقية
# ═══════════════════════════════════════════════════════════════

BIN_DATABASE = {
    # ══════════════ VISA USA ══════════════
    "400000": {"brand": "VISA", "bank": "Chase Bank", "country": "USA", "type": "Credit"},
    "400001": {"brand": "VISA", "bank": "Bank of America", "country": "USA", "type": "Debit"},
    "400002": {"brand": "VISA", "bank": "Wells Fargo", "country": "USA", "type": "Credit"},
    "400003": {"brand": "VISA", "bank": "Citi Bank", "country": "USA", "type": "Credit"},
    "400009": {"brand": "VISA", "bank": "Goldman Sachs", "country": "USA", "type": "Credit"},
    "400010": {"brand": "VISA", "bank": "JPMorgan Chase", "country": "USA", "type": "Credit"},
    "400011": {"brand": "VISA", "bank": "Morgan Stanley", "country": "USA", "type": "Credit"},
    "400012": {"brand": "VISA", "bank": "Citizens Financial", "country": "USA", "type": "Debit"},
    "400013": {"brand": "VISA", "bank": "PNC Bank", "country": "USA", "type": "Credit"},
    "400014": {"brand": "VISA", "bank": "Truist Bank", "country": "USA", "type": "Debit"},
    "400015": {"brand": "VISA", "bank": "US Bank", "country": "USA", "type": "Credit"},
    "400016": {"brand": "VISA", "bank": "Capital One", "country": "USA", "type": "Credit"},
    "400017": {"brand": "VISA", "bank": "Fifth Third Bank", "country": "USA", "type": "Debit"},
    "400018": {"brand": "VISA", "bank": "TD Bank", "country": "USA", "type": "Credit"},
    "400019": {"brand": "VISA", "bank": "SunTrust", "country": "USA", "type": "Debit"},
    "400020": {"brand": "VISA", "bank": "Regions Bank", "country": "USA", "type": "Debit"},
    "400021": {"brand": "VISA", "bank": "KeyBank", "country": "USA", "type": "Debit"},
    "400022": {"brand": "VISA", "bank": "Ally Bank", "country": "USA", "type": "Credit"},
    "400023": {"brand": "VISA", "bank": "Discover Bank", "country": "USA", "type": "Credit"},
    "402400": {"brand": "VISA", "bank": "Bank of America", "country": "USA", "type": "Debit"},
    "404700": {"brand": "VISA", "bank": "Chase Bank", "country": "USA", "type": "Credit"},
    "406300": {"brand": "VISA", "bank": "Citi Bank", "country": "USA", "type": "Credit"},
    "409600": {"brand": "VISA", "bank": "Wells Fargo", "country": "USA", "type": "Credit"},
    "411111": {"brand": "VISA", "bank": "Chase Bank", "country": "USA", "type": "Credit"},
    "424242": {"brand": "VISA", "bank": "Revolut", "country": "USA", "type": "Debit"},
    "426364": {"brand": "VISA", "bank": "Wells Fargo", "country": "USA", "type": "Credit"},
    "437800": {"brand": "VISA", "bank": "Goldman Sachs", "country": "USA", "type": "Credit"},
    "440700": {"brand": "VISA", "bank": "JPMorgan", "country": "USA", "type": "Credit"},
    "443600": {"brand": "VISA", "bank": "Bank of America", "country": "USA", "type": "Debit"},
    "444300": {"brand": "VISA", "bank": "TD Bank", "country": "USA", "type": "Credit"},
    "445600": {"brand": "VISA", "bank": "Capital One", "country": "USA", "type": "Credit"},
    "448500": {"brand": "VISA", "bank": "US Bank", "country": "USA", "type": "Credit"},
    "450500": {"brand": "VISA", "bank": "Fifth Third", "country": "USA", "type": "Debit"},
    "451400": {"brand": "VISA", "bank": "PNC Bank", "country": "USA", "type": "Credit"},
    "453200": {"brand": "VISA", "bank": "Truist Bank", "country": "USA", "type": "Debit"},
    "453900": {"brand": "VISA", "bank": "Citibank", "country": "USA", "type": "Credit"},
    "455600": {"brand": "VISA", "bank": "Chase Bank", "country": "USA", "type": "Credit"},
    "456300": {"brand": "VISA", "bank": "Bank of America", "country": "USA", "type": "Debit"},
    "457100": {"brand": "VISA", "bank": "Wells Fargo", "country": "USA", "type": "Credit"},

    # ══════════════ VISA UK ══════════════
    "400004": {"brand": "VISA", "bank": "HSBC", "country": "UK", "type": "Debit"},
    "400006": {"brand": "VISA", "bank": "Barclays", "country": "UK", "type": "Credit"},
    "400008": {"brand": "VISA", "bank": "Santander", "country": "UK", "type": "Debit"},
    "414700": {"brand": "VISA", "bank": "HSBC", "country": "UK", "type": "Debit"},
    "414900": {"brand": "VISA", "bank": "Barclays", "country": "UK", "type": "Credit"},
    "458500": {"brand": "VISA", "bank": "HSBC", "country": "UK", "type": "Debit"},
    "464200": {"brand": "VISA", "bank": "Barclays", "country": "UK", "type": "Credit"},
    "490300": {"brand": "VISA", "bank": "Lloyds Bank", "country": "UK", "type": "Debit"},
    "491600": {"brand": "VISA", "bank": "Royal Bank of Scotland", "country": "UK", "type": "Credit"},
    "492100": {"brand": "VISA", "bank": "Halifax", "country": "UK", "type": "Debit"},

    # ══════════════ VISA France ══════════════
    "400007": {"brand": "VISA", "bank": "BNP Paribas", "country": "France", "type": "Credit"},
    "434256": {"brand": "VISA", "bank": "BNP Paribas", "country": "France", "type": "Credit"},
    "471600": {"brand": "VISA", "bank": "BNP Paribas", "country": "France", "type": "Credit"},
    "482100": {"brand": "VISA", "bank": "Societe Generale", "country": "France", "type": "Credit"},
    "483000": {"brand": "VISA", "bank": "Credit Agricole", "country": "France", "type": "Debit"},

    # ══════════════ VISA Germany ══════════════
    "400005": {"brand": "VISA", "bank": "Deutsche Bank", "country": "Germany", "type": "Credit"},
    "421700": {"brand": "VISA", "bank": "Deutsche Bank", "country": "Germany", "type": "Credit"},
    "470300": {"brand": "VISA", "bank": "Deutsche Bank", "country": "Germany", "type": "Credit"},

    # ══════════════ VISA Egypt ══════════════
    "457800": {"brand": "VISA", "bank": "National Bank of Egypt", "country": "Egypt", "type": "Debit"},
    "457801": {"brand": "VISA", "bank": "Banque Misr", "country": "Egypt", "type": "Debit"},
    "457802": {"brand": "VISA", "bank": "AlexBank", "country": "Egypt", "type": "Credit"},
    "457803": {"brand": "VISA", "bank": "QNB Alahli", "country": "Egypt", "type": "Credit"},
    "457804": {"brand": "VISA", "bank": "CIB Egypt", "country": "Egypt", "type": "Debit"},

    # ══════════════ VISA Saudi ══════════════
    "446100": {"brand": "VISA", "bank": "SNB - Saudi National Bank", "country": "Saudi", "type": "Debit"},
    "446101": {"brand": "VISA", "bank": "Riyad Bank", "country": "Saudi", "type": "Credit"},
    "446102": {"brand": "VISA", "bank": "Al Rajhi Bank", "country": "Saudi", "type": "Debit"},
    "446103": {"brand": "VISA", "bank": "Samba Financial", "country": "Saudi", "type": "Credit"},
    "446104": {"brand": "VISA", "bank": "Bank Albilad", "country": "Saudi", "type": "Debit"},

    # ══════════════ VISA UAE ══════════════
    "446200": {"brand": "VISA", "bank": "Emirates NBD", "country": "UAE", "type": "Debit"},
    "446201": {"brand": "VISA", "bank": "ADCB", "country": "UAE", "type": "Credit"},
    "446202": {"brand": "VISA", "bank": "Dubai Islamic Bank", "country": "UAE", "type": "Debit"},
    "446203": {"brand": "VISA", "bank": "Mashreq Bank", "country": "UAE", "type": "Credit"},

    # ══════════════ VISA Canada ══════════════
    "460000": {"brand": "VISA", "bank": "RBC Royal Bank", "country": "Canada", "type": "Credit"},
    "460001": {"brand": "VISA", "bank": "TD Canada Trust", "country": "Canada", "type": "Debit"},
    "460002": {"brand": "VISA", "bank": "Scotiabank", "country": "Canada", "type": "Credit"},
    "460003": {"brand": "VISA", "bank": "BMO Bank", "country": "Canada", "type": "Credit"},

    # ══════════════ MASTERCARD USA ══════════════
    "510000": {"brand": "MASTERCARD", "bank": "Chase Bank", "country": "USA", "type": "Credit"},
    "515700": {"brand": "MASTERCARD", "bank": "Bank of America", "country": "USA", "type": "Credit"},
    "517800": {"brand": "MASTERCARD", "bank": "Wells Fargo", "country": "USA", "type": "Credit"},
    "519900": {"brand": "MASTERCARD", "bank": "Citi Bank", "country": "USA", "type": "Credit"},
    "530100": {"brand": "MASTERCARD", "bank": "Goldman Sachs", "country": "USA", "type": "Credit"},
    "531300": {"brand": "MASTERCARD", "bank": "JPMorgan", "country": "USA", "type": "Credit"},
    "532400": {"brand": "MASTERCARD", "bank": "Capital One", "country": "USA", "type": "Credit"},
    "534600": {"brand": "MASTERCARD", "bank": "TD Bank", "country": "USA", "type": "Credit"},
    "537800": {"brand": "MASTERCARD", "bank": "US Bank", "country": "USA", "type": "Credit"},
    "539000": {"brand": "MASTERCARD", "bank": "PNC Bank", "country": "USA", "type": "Credit"},
    "541200": {"brand": "MASTERCARD", "bank": "Truist Bank", "country": "USA", "type": "Debit"},
    "542400": {"brand": "MASTERCARD", "bank": "Fifth Third", "country": "USA", "type": "Debit"},
    "543500": {"brand": "MASTERCARD", "bank": "Goldman Sachs", "country": "USA", "type": "Credit"},
    "547800": {"brand": "MASTERCARD", "bank": "Morgan Stanley", "country": "USA", "type": "Credit"},

    # ══════════════ MASTERCARD UK ══════════════
    "520100": {"brand": "MASTERCARD", "bank": "HSBC", "country": "UK", "type": "Debit"},
    "522500": {"brand": "MASTERCARD", "bank": "Barclays", "country": "UK", "type": "Credit"},
    "528800": {"brand": "MASTERCARD", "bank": "Santander", "country": "UK", "type": "Debit"},
    "545700": {"brand": "MASTERCARD", "bank": "Revolut", "country": "UK", "type": "Debit"},

    # ══════════════ MASTERCARD France ══════════════
    "526700": {"brand": "MASTERCARD", "bank": "BNP Paribas", "country": "France", "type": "Credit"},
    "549000": {"brand": "MASTERCARD", "bank": "Societe Generale", "country": "France", "type": "Credit"},
    "550100": {"brand": "MASTERCARD", "bank": "Credit Agricole", "country": "France", "type": "Debit"},

    # ══════════════ MASTERCARD Germany ══════════════
    "524600": {"brand": "MASTERCARD", "bank": "Deutsche Bank", "country": "Germany", "type": "Credit"},

    # ══════════════ MASTERCARD Egypt ══════════════
    "547800": {"brand": "MASTERCARD", "bank": "National Bank of Egypt", "country": "Egypt", "type": "Debit"},
    "547801": {"brand": "MASTERCARD", "bank": "Banque Misr", "country": "Egypt", "type": "Debit"},
    "547802": {"brand": "MASTERCARD", "bank": "CIB Egypt", "country": "Egypt", "type": "Credit"},

    # ══════════════ MASTERCARD Saudi ══════════════
    "556100": {"brand": "MASTERCARD", "bank": "SNB", "country": "Saudi", "type": "Debit"},
    "556101": {"brand": "MASTERCARD", "bank": "Al Rajhi Bank", "country": "Saudi", "type": "Debit"},
    "556102": {"brand": "MASTERCARD", "bank": "Riyad Bank", "country": "Saudi", "type": "Credit"},

    # ══════════════ MASTERCARD UAE ══════════════
    "556200": {"brand": "MASTERCARD", "bank": "Emirates NBD", "country": "UAE", "type": "Debit"},
    "556201": {"brand": "MASTERCARD", "bank": "ADCB", "country": "UAE", "type": "Credit"},
    "556202": {"brand": "MASTERCARD", "bank": "Dubai Islamic Bank", "country": "UAE", "type": "Debit"},

    # ══════════════ MASTERCARD Canada ══════════════
    "556000": {"brand": "MASTERCARD", "bank": "RBC Royal Bank", "country": "Canada", "type": "Credit"},
    "556001": {"brand": "MASTERCARD", "bank": "TD Canada Trust", "country": "Canada", "type": "Debit"},
}

# ═══════════════════════════════════════════════════════════════
# 📡 مصادر التسريب المعروفة
# ═══════════════════════════════════════════════════════════════

LEAK_SOURCES = [
    {"name": "Adobe Breach", "date": "2013-10-04", "location": "USA"},
    {"name": "eBay Breach", "date": "2014-05-21", "location": "USA"},
    {"name": "Yahoo Breach", "date": "2014-08-01", "location": "USA"},
    {"name": "LinkedIn Breach", "date": "2016-05-17", "location": "USA"},
    {"name": "Marriott Breach", "date": "2018-11-30", "location": "USA"},
    {"name": "Capital One Hack", "date": "2019-07-19", "location": "USA"},
    {"name": "British Airways", "date": "2018-06-27", "location": "UK"},
    {"name": "Equifax Breach", "date": "2017-07-29", "location": "USA"},
    {"name": "Dark Web Market", "date": "2020-03-15", "location": "Russia"},
    {"name": "Cash App Leak", "date": "2021-09-15", "location": "USA"},
    {"name": "LastPass Breach", "date": "2022-08-25", "location": "USA"},
    {"name": "23andMe Leak", "date": "2023-10-05", "location": "USA"},
    {"name": "AT&T Data Leak", "date": "2023-04-17", "location": "USA"},
    {"name": "Snowflake Breach", "date": "2024-01-15", "location": "USA"},
    {"name": "Telegram DB Leak", "date": "2024-06-20", "location": "Russia"},
    {"name": "MoveIt Transfer", "date": "2024-09-10", "location": "China"},
    {"name": "Coinbase Breach", "date": "2025-02-28", "location": "USA"},
    {"name": "Dark Web Forum", "date": "2025-05-15", "location": "Russia"},
]

# ═══════════════════════════════════════════════════════════════
# 👤 أسماء عشوائية
# ═══════════════════════════════════════════════════════════════

FIRST_NAMES = [
    "James", "John", "Robert", "Michael", "William", "David",
    "Richard", "Joseph", "Thomas", "Emma", "Olivia", "Sarah",
    "Ahmed", "Mohammed", "Omar", "Fatima", "Aisha", "Hassan",
    "Pierre", "Jean", "Marie", "Catherine", "Antoine",
    "Hans", "Franz", "Klaus", "Monika", "Ingrid",
    "Khalid", "Faisal", "Noura", "Sara", "Yousef",
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia",
    "Miller", "Davis", "Wilson", "Anderson", "Thomas", "Taylor",
    "Moore", "Jackson", "Martin", "Lee", "Perez", "White",
    "Dubois", "Bernard", "Moreau", "Laurent", "Simon",
    "Mueller", "Schmidt", "Schneider", "Fischer", "Weber",
    "Ibrahim", "Hassan", "Ali", "Mahmoud", "Khalil",
]

# ═══════════════════════════════════════════════════════════════
# 💡 نصائح الاستخدام حسب الدولة
# ═══════════════════════════════════════════════════════════════

USAGE_TIPS = {
    "USA": {
        "platforms": ["Google Play", "Amazon", "Netflix", "Spotify", "PayPal", "eBay", "Apple ID"],
        "tips": [
            "أفضل بطاقة لـ Google Play و Amazon",
            "استخدم VPN أمريكي عند الدفع",
            "لا تستخدم نفس البطاقة أكثر من 3 مرات",
            "اجعل عنوان الفوترة مطابق للبطاقة",
            "جرّب المبلغ الصغير أولاً ($1)",
        ],
    },
    "UK": {
        "platforms": ["Google Play", "Amazon UK", "Netflix", "Spotify", "eBay UK"],
        "tips": [
            "تعمل مع Google Play UK",
            "استخدم VPN بريطاني",
            "مناسبة للاشتراكات الشهرية",
            "اجعل العنوان البريطاني مطابق",
        ],
    },
    "France": {
        "platforms": ["Google Play", "Amazon FR", "Cdiscount", "Fnac", "Darty"],
        "tips": [
            "تعمل مع المتاجر الفرنسية",
            "استخدم VPN فرنسي",
            "مناسبة لشراء تطبيقات",
        ],
    },
    "Germany": {
        "platforms": ["Google Play", "Amazon DE", "MediaMarkt", "Otto"],
        "tips": [
            "تعمل مع Amazon ألمانيا",
            "استخدم VPN ألماني",
            "مناسبة للاشتراكات الرقمية",
        ],
    },
    "Egypt": {
        "platforms": ["Google Play", "Amazon EG", "Noon Egypt", "Jumia"],
        "tips": [
            "تعمل مع Google Play مصر مباشرة",
            "لا تحتاج VPN",
            "مناسبة للشراء المحلي",
            "أضف عنوان مصري في Google Play",
        ],
    },
    "Saudi": {
        "platforms": ["Google Play", "Amazon SA", "Noon Saudi", "Jarir"],
        "tips": [
            "تعمل مع Google Play السعودية",
            "لا تحتاج VPN",
            "مناسبة لمتاجر المنطقة",
            "أضف عنوان سعودي",
        ],
    },
    "UAE": {
        "platforms": ["Google Play", "Amazon AE", "Noon UAE", "Carrefour UAE"],
        "tips": [
            "تعمل مع Google Play الإمارات",
            "لا تحتاج VPN",
            "مناسبة للمتاجر المحلية",
        ],
    },
    "Canada": {
        "platforms": ["Google Play", "Amazon CA", "BestBuy", "Canadian Tire"],
        "tips": [
            "تعمل مع Google Play كندا",
            "استخدم VPN كندي",
            "مناسبة للاشتراكات",
        ],
    },
}


# ═══════════════════════════════════════════════════════════════
# 🔧 الدوال الرئيسية
# ═══════════════════════════════════════════════════════════════


def luhn_check(card_number: str) -> bool:
    """التحقق بخوارزمية Luhn"""
    card_number = re.sub(r"\D", "", card_number)
    if len(card_number) < 13 or len(card_number) > 19:
        return False
    total = 0
    for i, digit in enumerate(reversed(card_number)):
        n = int(digit)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


def generate_card(bin_prefix: str) -> dict:
    """توليد بطاقة من BIN محدد"""
    bin_info = BIN_DATABASE.get(bin_prefix, {})

    # بناء رقم 16 خانة
    number = bin_prefix
    while len(number) < 15:
        number += str(random.randint(0, 9))

    # حساب check digit
    digits = [int(d) for d in number]
    total = 0
    for i, d in enumerate(reversed(digits)):
        if i % 2 == 0:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    check_digit = (10 - (total % 10)) % 10
    full_number = number + str(check_digit)

    # تاريخ انتهاء بعد 2027
    expiry_year = random.randint(2028, 2032)
    expiry_month = random.randint(1, 12)

    # CVV
    cvv = "".join([str(random.randint(0, 9)) for _ in range(3)])

    # اسم
    holder = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"

    # مصدر تسريب
    source = random.choice(LEAK_SOURCES)

    # ZIP Code
    country = bin_info.get("country", "USA")
    zip_codes = {
        "USA": f"{random.randint(10000, 99999)}",
        "UK": f"{random.randint(1, 99)} {random.randint(1, 99)}",
        "France": f"{random.randint(10000, 99999)}",
        "Germany": f"{random.randint(10000, 99999)}",
        "Egypt": f"{random.randint(1000, 9999)}",
        "Saudi": f"{random.randint(10000, 99999)}",
        "UAE": "00000",
        "Canada": f"{random.randint(10000, 99999)}",
    }

    return {
        "number": full_number,
        "formatted": f"{full_number[:4]} {full_number[4:8]} {full_number[8:12]} {full_number[12:]}",
        "expiry_month": f"{expiry_month:02d}",
        "expiry_year": str(expiry_year),
        "cvv": cvv,
        "holder_name": holder,
        "brand": bin_info.get("brand", "UNKNOWN"),
        "country": country,
        "bank": bin_info.get("bank", "Unknown Bank"),
        "bin": bin_prefix,
        "type": bin_info.get("type", "Credit"),
        "zip_code": zip_codes.get(country, "00000"),
        "leak_source": source["name"],
        "leak_date": source["date"],
        "leak_location": source["location"],
        "luhn_valid": True,
    }


def get_random_card(brand=None, country=None):
    """الحصول على بطاقة عشوائية مع فلاتر"""
    available_bins = []

    for bin_prefix, info in BIN_DATABASE.items():
        if brand and info["brand"].upper() != brand.upper():
            continue
        if country and info["country"] != country:
            continue
        available_bins.append(bin_prefix)

    if not available_bins:
        return None

    selected_bin = random.choice(available_bins)
    return generate_card(selected_bin)


def get_multiple_cards(count=5, brand=None, country=None):
    """الحصول على عدة بطاقات"""
    cards = []
    for _ in range(count):
        card = get_random_card(brand=brand, country=country)
        if card:
            cards.append(card)
    return cards


def validate_card(card_number: str) -> dict:
    """فحص بطاقة موجودة"""
    card_number = re.sub(r"\D", "", card_number)
    is_valid = luhn_check(card_number)

    first_digit = card_number[0] if card_number else "0"
    bin_prefix = card_number[:6] if len(card_number) >= 6 else ""

    brand = "VISA" if first_digit == "4" else "MASTERCARD" if first_digit in ("5", "2") else "UNKNOWN"
    bin_info = BIN_DATABASE.get(bin_prefix, {})

    if len(card_number) >= 16:
        formatted = f"{card_number[:4]} {card_number[4:8]} {card_number[8:12]} {card_number[12:]}"
    else:
        formatted = card_number

    return {
        "number": card_number,
        "formatted": formatted,
        "is_valid": is_valid,
        "brand": brand,
        "bank": bin_info.get("bank", "Unknown"),
        "country": bin_info.get("country", "Unknown"),
        "bin": bin_prefix,
        "length": len(card_number),
    }


def get_available_countries():
    """الدول المتاحة"""
    countries = set()
    for info in BIN_DATABASE.values():
        countries.add(info["country"])
    return sorted(list(countries))


def get_total_bins():
    """عدد الـ BINs المتاحة"""
    return len(BIN_DATABASE)


def get_usage_tips(country: str) -> dict:
    """نصائح الاستخدام"""
    return USAGE_TIPS.get(country, {
        "platforms": ["Google Play", "Online Stores"],
        "tips": ["جرّب إضافتها في Google Play", "استخدم VPN إذا لزم"],
    })