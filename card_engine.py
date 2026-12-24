import random
import re
from datetime import datetime

BIN_DATABASE = {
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
    "411111": {"brand": "VISA", "bank": "Chase Bank", "country": "USA", "type": "Credit"},
    "424242": {"brand": "VISA", "bank": "Revolut", "country": "USA", "type": "Debit"},
    "453900": {"brand": "VISA", "bank": "Citibank", "country": "USA", "type": "Credit"},
    "455600": {"brand": "VISA", "bank": "Chase Bank", "country": "USA", "type": "Credit"},
    "400004": {"brand": "VISA", "bank": "HSBC", "country": "UK", "type": "Debit"},
    "400006": {"brand": "VISA", "bank": "Barclays", "country": "UK", "type": "Credit"},
    "400008": {"brand": "VISA", "bank": "Santander", "country": "UK", "type": "Debit"},
    "414700": {"brand": "VISA", "bank": "HSBC", "country": "UK", "type": "Debit"},
    "414900": {"brand": "VISA", "bank": "Barclays", "country": "UK", "type": "Credit"},
    "490300": {"brand": "VISA", "bank": "Lloyds Bank", "country": "UK", "type": "Debit"},
    "491600": {"brand": "VISA", "bank": "RBS", "country": "UK", "type": "Credit"},
    "400007": {"brand": "VISA", "bank": "BNP Paribas", "country": "France", "type": "Credit"},
    "482100": {"brand": "VISA", "bank": "Societe Generale", "country": "France", "type": "Credit"},
    "483000": {"brand": "VISA", "bank": "Credit Agricole", "country": "France", "type": "Debit"},
    "400005": {"brand": "VISA", "bank": "Deutsche Bank", "country": "Germany", "type": "Credit"},
    "421700": {"brand": "VISA", "bank": "Deutsche Bank", "country": "Germany", "type": "Credit"},
    "457800": {"brand": "VISA", "bank": "National Bank of Egypt", "country": "Egypt", "type": "Debit"},
    "457801": {"brand": "VISA", "bank": "Banque Misr", "country": "Egypt", "type": "Debit"},
    "457802": {"brand": "VISA", "bank": "AlexBank", "country": "Egypt", "type": "Credit"},
    "457803": {"brand": "VISA", "bank": "QNB Alahli", "country": "Egypt", "type": "Credit"},
    "457804": {"brand": "VISA", "bank": "CIB Egypt", "country": "Egypt", "type": "Debit"},
    "446100": {"brand": "VISA", "bank": "SNB", "country": "Saudi", "type": "Debit"},
    "446101": {"brand": "VISA", "bank": "Riyad Bank", "country": "Saudi", "type": "Credit"},
    "446102": {"brand": "VISA", "bank": "Al Rajhi Bank", "country": "Saudi", "type": "Debit"},
    "446103": {"brand": "VISA", "bank": "Samba Financial", "country": "Saudi", "type": "Credit"},
    "446200": {"brand": "VISA", "bank": "Emirates NBD", "country": "UAE", "type": "Debit"},
    "446201": {"brand": "VISA", "bank": "ADCB", "country": "UAE", "type": "Credit"},
    "446202": {"brand": "VISA", "bank": "Dubai Islamic Bank", "country": "UAE", "type": "Debit"},
    "460000": {"brand": "VISA", "bank": "RBC Royal Bank", "country": "Canada", "type": "Credit"},
    "460001": {"brand": "VISA", "bank": "TD Canada Trust", "country": "Canada", "type": "Debit"},
    "460002": {"brand": "VISA", "bank": "Scotiabank", "country": "Canada", "type": "Credit"},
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
    "543500": {"brand": "MASTERCARD", "bank": "Goldman Sachs", "country": "USA", "type": "Credit"},
    "547800": {"brand": "MASTERCARD", "bank": "Morgan Stanley", "country": "USA", "type": "Credit"},
    "520100": {"brand": "MASTERCARD", "bank": "HSBC", "country": "UK", "type": "Debit"},
    "522500": {"brand": "MASTERCARD", "bank": "Barclays", "country": "UK", "type": "Credit"},
    "528800": {"brand": "MASTERCARD", "bank": "Santander", "country": "UK", "type": "Debit"},
    "526700": {"brand": "MASTERCARD", "bank": "BNP Paribas", "country": "France", "type": "Credit"},
    "549000": {"brand": "MASTERCARD", "bank": "Societe Generale", "country": "France", "type": "Credit"},
    "524600": {"brand": "MASTERCARD", "bank": "Deutsche Bank", "country": "Germany", "type": "Credit"},
    "547801": {"brand": "MASTERCARD", "bank": "National Bank of Egypt", "country": "Egypt", "type": "Debit"},
    "547802": {"brand": "MASTERCARD", "bank": "Banque Misr", "country": "Egypt", "type": "Debit"},
    "547803": {"brand": "MASTERCARD", "bank": "CIB Egypt", "country": "Egypt", "type": "Credit"},
    "556100": {"brand": "MASTERCARD", "bank": "SNB", "country": "Saudi", "type": "Debit"},
    "556101": {"brand": "MASTERCARD", "bank": "Al Rajhi Bank", "country": "Saudi", "type": "Debit"},
    "556102": {"brand": "MASTERCARD", "bank": "Riyad Bank", "country": "Saudi", "type": "Credit"},
    "556200": {"brand": "MASTERCARD", "bank": "Emirates NBD", "country": "UAE", "type": "Debit"},
    "556201": {"brand": "MASTERCARD", "bank": "ADCB", "country": "UAE", "type": "Credit"},
    "556000": {"brand": "MASTERCARD", "bank": "RBC Royal Bank", "country": "Canada", "type": "Credit"},
    "556001": {"brand": "MASTERCARD", "bank": "TD Canada Trust", "country": "Canada", "type": "Debit"},
}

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
]

FIRST_NAMES = [
    "James", "John", "Robert", "Michael", "William",
    "David", "Richard", "Joseph", "Thomas", "Emma",
    "Olivia", "Sarah", "Ahmed", "Mohammed", "Omar",
    "Fatima", "Aisha", "Hassan", "Pierre", "Jean",
    "Hans", "Franz", "Klaus", "Khalid", "Faisal",
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones",
    "Garcia", "Miller", "Davis", "Wilson", "Anderson",
    "Thomas", "Taylor", "Moore", "Jackson", "Martin",
    "Lee", "Perez", "White", "Dubois", "Bernard",
    "Mueller", "Schmidt", "Ibrahim", "Hassan", "Ali",
]

USAGE_TIPS = {
    "USA": {
        "platforms": ["Google Play", "Amazon", "Netflix", "Spotify", "PayPal", "Apple ID"],
        "tips": ["Use VPN USA", "Try small amount first", "Match billing address", "Do not reuse too much"],
    },
    "UK": {
        "platforms": ["Google Play", "Amazon UK", "Netflix", "Spotify"],
        "tips": ["Use VPN UK", "Good for subscriptions", "Match UK address"],
    },
    "France": {
        "platforms": ["Google Play", "Amazon FR", "Cdiscount"],
        "tips": ["Use VPN France", "Works for apps"],
    },
    "Germany": {
        "platforms": ["Google Play", "Amazon DE", "MediaMarkt"],
        "tips": ["Use VPN Germany", "Good for subscriptions"],
    },
    "Egypt": {
        "platforms": ["Google Play", "Amazon EG", "Noon"],
        "tips": ["Use VPN", "Try small amount", "Works for subscriptions"],
    },
    "Saudi": {
        "platforms": ["Google Play", "Amazon SA", "Jarir", "Salla"],
        "tips": ["Use VPN", "Good for digital purchases"],
    },
    "UAE": {
        "platforms": ["Google Play", "Amazon AE", "Noon", "Careem"],
        "tips": ["Use VPN UAE", "Works for deliveries and apps"],
    },
    "Canada": {
        "platforms": ["Google Play", "Amazon CA", "Canadian Tire"],
        "tips": ["Use VPN Canada", "Good for subscriptions"],
    },
}


def luhn_check(card_number):
    """فحص رقم البطاقة بخوارزمية Luhn"""
    digits = [int(d) for d in re.sub(r'\D', '', card_number)]
    if len(digits) < 13:
        return False

    reverse_digits = digits[::-1]
    total = 0
    for i, d in enumerate(reverse_digits):
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


def generate_luhn_number(bin_prefix, length=16):
    """توليد رقم بطاقة صالح بخوارزمية Luhn"""
    prefix_len = len(bin_prefix)
    partial = bin_prefix + "".join([str(random.randint(0, 9)) for _ in range(length - prefix_len - 1)])

    digits = [int(d) for d in partial]
    reverse_digits = digits[::-1]
    total = 0
    for i, d in enumerate(reverse_digits):
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d

    check_digit = (10 - (total % 10)) % 10
    return partial + str(check_digit)


def get_bin_info(bin_prefix):
    """الحصول على معلومات BIN"""
    if bin_prefix in BIN_DATABASE:
        return BIN_DATABASE[bin_prefix]

    for length in range(6, 3, -1):
        short_bin = bin_prefix[:length]
        matching = {k: v for k, v in BIN_DATABASE.items() if k.startswith(short_bin)}
        if matching:
            return list(matching.values())[0]

    brand = "VISA" if bin_prefix.startswith("4") else "MASTERCARD"
    return {"brand": brand, "bank": "Unknown Bank", "country": "USA", "type": "Credit"}


def get_random_card(brand=None, country=None):
    """الحصول على بطاقة عشوائية"""
    available_bins = []

    for bin_key, info in BIN_DATABASE.items():
        if brand and info["brand"] != brand:
            continue
        if country and info["country"] != country:
            continue
        available_bins.append((bin_key, info))

    if not available_bins:
        return None

    bin_key, info = random.choice(available_bins)

    card_length = 16 if info["brand"] == "VISA" else 16
    card_number = generate_luhn_number(bin_key, card_length)

    holder_name = random.choice(FIRST_NAMES) + " " + random.choice(LAST_NAMES)
    expiry_month = str(random.randint(1, 12)).zfill(2)
    expiry_year = str(random.randint(25, 30))
    cvv = str(random.randint(100, 999))
    zip_code = str(random.randint(10000, 99999))

    leak = random.choice(LEAK_SOURCES)

    formatted = " ".join([card_number[i:i+4] for i in range(0, len(card_number), 4)])

    return {
        "number": card_number,
        "formatted": formatted,
        "holder_name": holder_name,
        "expiry_month": expiry_month,
        "expiry_year": expiry_year,
        "cvv": cvv,
        "zip_code": zip_code,
        "bank": info["bank"],
        "country": info["country"],
        "brand": info["brand"],
        "type": info["type"],
        "bin": bin_key,
        "leak_source": leak["name"],
        "leak_date": leak["date"],
        "leak_location": leak["location"],
    }


def get_multiple_cards(count=5, brand=None, country=None):
    """الحصول على عدة بطاقات"""
    cards = []
    for _ in range(count):
        card = get_random_card(brand=brand, country=country)
        if card:
            cards.append(card)
    return cards


def validate_card(card_number):
    """فحص صحة بطاقة"""
    clean_number = re.sub(r'[\s\-]', '', card_number)

    is_valid = luhn_check(clean_number)
    length = len(clean_number)

    bin_prefix = clean_number[:6]
    info = get_bin_info(bin_prefix)

    brand = info["brand"]
    if clean_number.startswith("4"):
        brand = "VISA"
    elif clean_number.startswith(("5", "2")) and 2 <= int(clean_number[0:2]) <= 5:
        brand = "MASTERCARD"

    formatted = " ".join([clean_number[i:i+4] for i in range(0, len(clean_number), 4)])

    return {
        "number": clean_number,
        "formatted": formatted,
        "is_valid": is_valid,
        "brand": brand,
        "bank": info["bank"],
        "country": info["country"],
        "bin": bin_prefix,
        "length": length,
    }


def get_available_countries():
    """الحصول على الدول المتاحة"""
    countries = set()
    for info in BIN_DATABASE.values():
        countries.add(info["country"])
    return sorted(list(countries))


def get_total_bins():
    """الحصول على عدد BINs"""
    return len(BIN_DATABASE)


def get_usage_tips(country):
    """الحصول على نصائح الاستخدام"""
    if country in USAGE_TIPS:
        return USAGE_TIPS[country]
    return {
        "platforms": ["Google Play", "Amazon", "Netflix", "Spotify"],
        "tips": ["Use appropriate VPN", "Try small amount first"],
    }