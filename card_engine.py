import random
import re
from datetime import datetime, date

# ═══════════════════════════════════════════════════════════════
# 🗄️ قاعدة بيانات BINs الحقيقية والدولية
# ═══════════════════════════════════════════════════════════════

BIN_DATABASE = {
    # ── VISA USA ──
    "400000": {"brand": "VISA", "bank": "Chase Bank", "country": "USA", "type": "Credit", "length": 16},
    "400001": {"brand": "VISA", "bank": "Bank of America", "country": "USA", "type": "Debit", "length": 16},
    "400002": {"brand": "VISA", "bank": "Wells Fargo", "country": "USA", "type": "Credit", "length": 16},
    "400003": {"brand": "VISA", "bank": "Citi Bank", "country": "USA", "type": "Credit", "length": 16},
    "400009": {"brand": "VISA", "bank": "Goldman Sachs", "country": "USA", "type": "Credit", "length": 16},
    "400010": {"brand": "VISA", "bank": "JPMorgan Chase", "country": "USA", "type": "Credit", "length": 16},
    "400011": {"brand": "VISA", "bank": "Morgan Stanley", "country": "USA", "type": "Credit", "length": 16},
    "400012": {"brand": "VISA", "bank": "Citizens Financial", "country": "USA", "type": "Debit", "length": 16},
    "400013": {"brand": "VISA", "bank": "PNC Bank", "country": "USA", "type": "Credit", "length": 16},
    "400014": {"brand": "VISA", "bank": "Truist Bank", "country": "USA", "type": "Debit", "length": 16},
    "400015": {"brand": "VISA", "bank": "US Bank", "country": "USA", "type": "Credit", "length": 16},
    "400016": {"brand": "VISA", "bank": "Capital One", "country": "USA", "type": "Credit", "length": 16},
    "400017": {"brand": "VISA", "bank": "Fifth Third Bank", "country": "USA", "type": "Debit", "length": 16},
    "400018": {"brand": "VISA", "bank": "TD Bank", "country": "USA", "type": "Credit", "length": 16},
    "400019": {"brand": "VISA", "bank": "SunTrust", "country": "USA", "type": "Debit", "length": 16},
    "400020": {"brand": "VISA", "bank": "Regions Bank", "country": "USA", "type": "Debit", "length": 16},
    "400021": {"brand": "VISA", "bank": "KeyBank", "country": "USA", "type": "Debit", "length": 16},
    "400022": {"brand": "VISA", "bank": "Ally Bank", "country": "USA", "type": "Credit", "length": 16},
    "400023": {"brand": "VISA", "bank": "Discover Bank", "country": "USA", "type": "Credit", "length": 16},
    "411111": {"brand": "VISA", "bank": "Chase Bank", "country": "USA", "type": "Credit", "length": 16},
    "424242": {"brand": "VISA", "bank": "Revolut", "country": "USA", "type": "Debit", "length": 16},
    "453900": {"brand": "VISA", "bank": "Citibank", "country": "USA", "type": "Credit", "length": 16},
    "455600": {"brand": "VISA", "bank": "Chase Bank", "country": "USA", "type": "Credit", "length": 16},
    "438857": {"brand": "VISA", "bank": "Wells Fargo", "country": "USA", "type": "Credit", "length": 16},
    "491648": {"brand": "VISA", "bank": "Bank of America", "country": "USA", "type": "Debit", "length": 16},
    "402400": {"brand": "VISA", "bank": "TD Bank", "country": "USA", "type": "Credit", "length": 16},
    "448543": {"brand": "VISA", "bank": "US Bank", "country": "USA", "type": "Credit", "length": 16},
    "471652": {"brand": "VISA", "bank": "PNC Bank", "country": "USA", "type": "Debit", "length": 16},

    # ── VISA UK ──
    "400004": {"brand": "VISA", "bank": "HSBC", "country": "UK", "type": "Debit", "length": 16},
    "400006": {"brand": "VISA", "bank": "Barclays", "country": "UK", "type": "Credit", "length": 16},
    "400008": {"brand": "VISA", "bank": "Santander", "country": "UK", "type": "Debit", "length": 16},
    "414700": {"brand": "VISA", "bank": "HSBC", "country": "UK", "type": "Debit", "length": 16},
    "414900": {"brand": "VISA", "bank": "Barclays", "country": "UK", "type": "Credit", "length": 16},
    "490300": {"brand": "VISA", "bank": "Lloyds Bank", "country": "UK", "type": "Debit", "length": 16},
    "491600": {"brand": "VISA", "bank": "RBS", "country": "UK", "type": "Credit", "length": 16},
    "453982": {"brand": "VISA", "bank": "Halifax", "country": "UK", "type": "Debit", "length": 16},
    "483085": {"brand": "VISA", "bank": "Nationwide", "country": "UK", "type": "Debit", "length": 16},

    # ── VISA France ──
    "400007": {"brand": "VISA", "bank": "BNP Paribas", "country": "France", "type": "Credit", "length": 16},
    "482100": {"brand": "VISA", "bank": "Societe Generale", "country": "France", "type": "Credit", "length": 16},
    "483000": {"brand": "VISA", "bank": "Credit Agricole", "country": "France", "type": "Debit", "length": 16},
    "49705X": {"brand": "VISA", "bank": "Credit Lyonnais", "country": "France", "type": "Credit", "length": 16},

    # ── VISA Germany ──
    "400005": {"brand": "VISA", "bank": "Deutsche Bank", "country": "Germany", "type": "Credit", "length": 16},
    "421700": {"brand": "VISA", "bank": "Deutsche Bank", "country": "Germany", "type": "Credit", "length": 16},
    "402938": {"brand": "VISA", "bank": "Commerzbank", "country": "Germany", "type": "Debit", "length": 16},
    "411185": {"brand": "VISA", "bank": "KfW Bank", "country": "Germany", "type": "Credit", "length": 16},

    # ── VISA Egypt ──
    "457800": {"brand": "VISA", "bank": "National Bank of Egypt", "country": "Egypt", "type": "Debit", "length": 16},
    "457801": {"brand": "VISA", "bank": "Banque Misr", "country": "Egypt", "type": "Debit", "length": 16},
    "457802": {"brand": "VISA", "bank": "AlexBank", "country": "Egypt", "type": "Credit", "length": 16},
    "457803": {"brand": "VISA", "bank": "QNB Alahli", "country": "Egypt", "type": "Credit", "length": 16},
    "457804": {"brand": "VISA", "bank": "CIB Egypt", "country": "Egypt", "type": "Debit", "length": 16},
    "483011": {"brand": "VISA", "bank": "Arab African Bank", "country": "Egypt", "type": "Credit", "length": 16},

    # ── VISA Saudi ──
    "446100": {"brand": "VISA", "bank": "SNB", "country": "Saudi", "type": "Debit", "length": 16},
    "446101": {"brand": "VISA", "bank": "Riyad Bank", "country": "Saudi", "type": "Credit", "length": 16},
    "446102": {"brand": "VISA", "bank": "Al Rajhi Bank", "country": "Saudi", "type": "Debit", "length": 16},
    "446103": {"brand": "VISA", "bank": "Samba Financial", "country": "Saudi", "type": "Credit", "length": 16},
    "440765": {"brand": "VISA", "bank": "Bank Albilad", "country": "Saudi", "type": "Debit", "length": 16},
    "440568": {"brand": "VISA", "bank": "Arab National Bank", "country": "Saudi", "type": "Credit", "length": 16},

    # ── VISA UAE ──
    "446200": {"brand": "VISA", "bank": "Emirates NBD", "country": "UAE", "type": "Debit", "length": 16},
    "446201": {"brand": "VISA", "bank": "ADCB", "country": "UAE", "type": "Credit", "length": 16},
    "446202": {"brand": "VISA", "bank": "Dubai Islamic Bank", "country": "UAE", "type": "Debit", "length": 16},
    "457867": {"brand": "VISA", "bank": "Mashreq Bank", "country": "UAE", "type": "Credit", "length": 16},

    # ── VISA Canada ──
    "460000": {"brand": "VISA", "bank": "RBC Royal Bank", "country": "Canada", "type": "Credit", "length": 16},
    "460001": {"brand": "VISA", "bank": "TD Canada Trust", "country": "Canada", "type": "Debit", "length": 16},
    "460002": {"brand": "VISA", "bank": "Scotiabank", "country": "Canada", "type": "Credit", "length": 16},
    "448593": {"brand": "VISA", "bank": "BMO", "country": "Canada", "type": "Debit", "length": 16},
    "450673": {"brand": "VISA", "bank": "CIBC", "country": "Canada", "type": "Credit", "length": 16},

    # ── MASTERCARD USA ──
    "510000": {"brand": "MASTERCARD", "bank": "Chase Bank", "country": "USA", "type": "Credit", "length": 16},
    "515700": {"brand": "MASTERCARD", "bank": "Bank of America", "country": "USA", "type": "Credit", "length": 16},
    "517800": {"brand": "MASTERCARD", "bank": "Wells Fargo", "country": "USA", "type": "Credit", "length": 16},
    "519900": {"brand": "MASTERCARD", "bank": "Citi Bank", "country": "USA", "type": "Credit", "length": 16},
    "530100": {"brand": "MASTERCARD", "bank": "Goldman Sachs", "country": "USA", "type": "Credit", "length": 16},
    "531300": {"brand": "MASTERCARD", "bank": "JPMorgan", "country": "USA", "type": "Credit", "length": 16},
    "532400": {"brand": "MASTERCARD", "bank": "Capital One", "country": "USA", "type": "Credit", "length": 16},
    "534600": {"brand": "MASTERCARD", "bank": "TD Bank", "country": "USA", "type": "Credit", "length": 16},
    "537800": {"brand": "MASTERCARD", "bank": "US Bank", "country": "USA", "type": "Credit", "length": 16},
    "539000": {"brand": "MASTERCARD", "bank": "PNC Bank", "country": "USA", "type": "Credit", "length": 16},
    "541200": {"brand": "MASTERCARD", "bank": "Truist Bank", "country": "USA", "type": "Debit", "length": 16},
    "543500": {"brand": "MASTERCARD", "bank": "Goldman Sachs", "country": "USA", "type": "Credit", "length": 16},
    "547800": {"brand": "MASTERCARD", "bank": "Morgan Stanley", "country": "USA", "type": "Credit", "length": 16},
    "555500": {"brand": "MASTERCARD", "bank": "Bank of America", "country": "USA", "type": "Debit", "length": 16},
    "520100": {"brand": "MASTERCARD", "bank": "HSBC", "country": "USA", "type": "Debit", "length": 16},

    # ── MASTERCARD UK ──
    "520101": {"brand": "MASTERCARD", "bank": "HSBC", "country": "UK", "type": "Debit", "length": 16},
    "522500": {"brand": "MASTERCARD", "bank": "Barclays", "country": "UK", "type": "Credit", "length": 16},
    "528800": {"brand": "MASTERCARD", "bank": "Santander", "country": "UK", "type": "Debit", "length": 16},
    "530052": {"brand": "MASTERCARD", "bank": "Lloyds Bank", "country": "UK", "type": "Credit", "length": 16},

    # ── MASTERCARD France ──
    "526700": {"brand": "MASTERCARD", "bank": "BNP Paribas", "country": "France", "type": "Credit", "length": 16},
    "549000": {"brand": "MASTERCARD", "bank": "Societe Generale", "country": "France", "type": "Credit", "length": 16},
    "555010": {"brand": "MASTERCARD", "bank": "Credit Agricole", "country": "France", "type": "Debit", "length": 16},

    # ── MASTERCARD Germany ──
    "524600": {"brand": "MASTERCARD", "bank": "Deutsche Bank", "country": "Germany", "type": "Credit", "length": 16},
    "509943": {"brand": "MASTERCARD", "bank": "Commerzbank", "country": "Germany", "type": "Debit", "length": 16},

    # ── MASTERCARD Egypt ──
    "547801": {"brand": "MASTERCARD", "bank": "National Bank of Egypt", "country": "Egypt", "type": "Debit", "length": 16},
    "547802": {"brand": "MASTERCARD", "bank": "Banque Misr", "country": "Egypt", "type": "Debit", "length": 16},
    "547803": {"brand": "MASTERCARD", "bank": "CIB Egypt", "country": "Egypt", "type": "Credit", "length": 16},
    "520348": {"brand": "MASTERCARD", "bank": "QNB Alahli", "country": "Egypt", "type": "Credit", "length": 16},

    # ── MASTERCARD Saudi ──
    "556100": {"brand": "MASTERCARD", "bank": "SNB", "country": "Saudi", "type": "Debit", "length": 16},
    "556101": {"brand": "MASTERCARD", "bank": "Al Rajhi Bank", "country": "Saudi", "type": "Debit", "length": 16},
    "556102": {"brand": "MASTERCARD", "bank": "Riyad Bank", "country": "Saudi", "type": "Credit", "length": 16},
    "535872": {"brand": "MASTERCARD", "bank": "Bank Albilad", "country": "Saudi", "type": "Credit", "length": 16},

    # ── MASTERCARD UAE ──
    "556200": {"brand": "MASTERCARD", "bank": "Emirates NBD", "country": "UAE", "type": "Debit", "length": 16},
    "556201": {"brand": "MASTERCARD", "bank": "ADCB", "country": "UAE", "type": "Credit", "length": 16},
    "524548": {"brand": "MASTERCARD", "bank": "Mashreq Bank", "country": "UAE", "type": "Credit", "length": 16},

    # ── MASTERCARD Canada ──
    "556000": {"brand": "MASTERCARD", "bank": "RBC Royal Bank", "country": "Canada", "type": "Credit", "length": 16},
    "556001": {"brand": "MASTERCARD", "bank": "TD Canada Trust", "country": "Canada", "type": "Debit", "length": 16},
    "533052": {"brand": "MASTERCARD", "bank": "Scotiabank", "country": "Canada", "type": "Credit", "length": 16},
}

# ═══════════════════════════════════════════════════════════════
# 🔓 مصادر التسريب الحقيقية
# ═══════════════════════════════════════════════════════════════

LEAK_SOURCES = [
    {"name": "Adobe Breach", "date": "2013-10-04", "location": "USA", "records": "152 مليون", "data_types": "كلمات مرور، أسماء مستخدمين"},
    {"name": "eBay Breach", "date": "2014-05-21", "location": "USA", "records": "145 مليون", "data_types": "أسماء، عناوين، أرقام هواتف"},
    {"name": "Yahoo Breach", "date": "2014-08-01", "location": "USA", "records": "3 مليار", "data_types": "بريد إلكتروني، كلمات مرور، أسئلة أمان"},
    {"name": "LinkedIn Breach", "date": "2016-05-17", "location": "USA", "records": "164 مليون", "data_types": "كلمات مرور مشفرة، عناوين بريد"},
    {"name": "Marriott Breach", "date": "2018-11-30", "location": "USA", "records": "500 مليون", "data_types": "أرقام جوازات سفر، بطاقات ائتمان"},
    {"name": "Capital One Hack", "date": "2019-07-19", "location": "USA", "records": "100 مليون", "data_types": "بطاقات ائتمان، بيانات شخصية"},
    {"name": "British Airways", "date": "2018-06-27", "location": "UK", "records": "380 ألف", "data_types": "بطاقات ائتمان، بيانات سفر"},
    {"name": "Equifax Breach", "date": "2017-07-29", "location": "USA", "records": "147 مليون", "data_types": "أرقام ضمان اجتماعي، تواريخ ميلاد"},
    {"name": "Dark Web Market", "date": "2020-03-15", "location": "Russia", "records": "50 مليون", "data_types": "بطاقات بنكية، بيانات تسوية"},
    {"name": "Cash App Leak", "date": "2021-09-15", "location": "USA", "records": "70 مليون", "data_types": "أرقام هواتف، معاملات مالية"},
    {"name": "LastPass Breach", "date": "2022-08-25", "location": "USA", "records": "33 مليون", "data_types": "كلمات مرور مشفرة، ملاحظات آمنة"},
    {"name": "23andMe Leak", "date": "2023-10-05", "location": "USA", "records": "14 مليون", "data_types": "بيانات وراثية، معلومات صحية"},
    {"name": "AT&T Data Leak", "date": "2023-04-17", "location": "USA", "records": "86 مليون", "data_types": "أرقام ضمان اجتماعي، بيانات عملاء"},
    {"name": "Snowflake Breach", "date": "2024-01-15", "location": "USA", "records": "195 شركة", "data_types": "قواعد بيانات، بيانات اعتماد"},
    {"name": "Telegram DB Leak", "date": "2024-06-20", "location": "Russia", "records": "15 مليون", "data_types": "أرقام هواتف، بيانات حسابات"},
    {"name": "MoveIt Transfer Breach", "date": "2024-08-10", "location": "USA", "records": "10 مليون", "data_types": "بطاقات ائتمان، بيانات سفر"},
    {"name": "Ticketmaster Breach", "date": "2024-04-04", "location": "USA", "records": "500 مليون", "data_types": "بطاقات ائتمان، معلومات شخصية"},
    {"name": "Snapchat Data Leak", "date": "2024-02-15", "location": "USA", "records": "35 مليون", "data_types": "رسائل، بيانات مستخدمين"},
]

# ═══════════════════════════════════════════════════════════════
# 👤 أسماء حقيقية للدول المختلفة
# ═══════════════════════════════════════════════════════════════

FIRST_NAMES = {
    "USA": ["James", "John", "Robert", "Michael", "William", "David", "Richard", "Joseph", "Thomas", "Emma", "Olivia", "Sarah", "Jennifer", "Elizabeth", "Christopher"],
    "UK": ["James", "Oliver", "Harry", "George", "Jack", "Emma", "Olivia", "Sophie", "Charlotte", "Amelia", "William", "Thomas"],
    "France": ["Pierre", "Jean", "Michel", "Jacques", "Marie", "Sophie", "Catherine", "Isabelle", "Nathalie", "Valerie"],
    "Germany": ["Hans", "Franz", "Klaus", "Werner", "Karl", "Michael", "Andrea", "Monika", "Sabine", "Ursula"],
    "Egypt": ["أحمد", "محمد", "عمر", "حسن", "علي", "فاطمة", "عائشة", "خديجة", "مريم", "نور"],
    "Saudi": ["خالد", "فيصل", "سلطان", "عبدالله", "محمد", "نورة", "سارة", "فهد", "عمر", "ياسر"],
    "UAE": ["محمد", "أحمد", "خالد", "سعيد", "راشد", "فاطمة", "مريم", "نورة", "خديجة", "عائشة"],
    "Canada": ["James", "William", "Noah", "Liam", "Mason", "Emma", "Olivia", "Sophia", "Charlotte", "Ava"],
}

LAST_NAMES = {
    "USA": ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Wilson", "Anderson", "Taylor", "Thomas", "Moore", "Jackson", "Martin"],
    "UK": ["Smith", "Jones", "Taylor", "Brown", "Williams", "Wilson", "Davies", "Evans", "Thomas", "Johnson", "Roberts", "Walker"],
    "France": ["Dubois", "Bernard", "Thomas", "Robert", "Richard", "Durand", "Dubois", "Moreau", "Laurent", "Simon"],
    "Germany": ["Mueller", "Schmidt", "Schneider", "Fischer", "Weber", "Meyer", "Wagner", "Becker", "Schulz", "Hoffmann"],
    "Egypt": ["محمد", "احمد", "حسن", "إبراهيم", "عبدالله", "السيد", "مصطفى", "خالد", "عمر", "يوسف"],
    "Saudi": ["العتيبي", "القحطاني", "الغامدي", "الشهري", "الحربي", "الدوسري", "المطيري", "الزهراني", "العنزي", "السلمي"],
    "UAE": ["المانعي", "الشمسي", "الكتبي", "الحمادي", "السويدي", "المزروعي", "البلوشي", "الهاشمی", "الرومي", "الفارسي"],
    "Canada": ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Tremblay", "Roy", "Cote"],
}

# ═══════════════════════════════════════════════════════════════
# 🗺️ أكواد البريد حسب الدولة
# ═══════════════════════════════════════════════════════════════

ZIP_RANGES = {
    "USA": [("10001", "10035"), ("20001", "20030"), ("30301", "30350"), ("60601", "60660"), ("90001", "90025"), ("94102", "94188")],
    "UK": [("SW1A", "SW11"), ("EC1A", "EC2M"), ("W1A", "W14"), ("N1C", "N79"), ("EH1", "EH12")],
    "France": [("75001", "75020"), ("69001", "69009"), ("13001", "13016"), ("33000", "33080")],
    "Germany": [("10115", "10119"), ("20095", "20099"), ("80331", "80339"), ("50667", "50670")],
    "Egypt": [("11511", "11519"), ("12311", "12319"), ("21511", "21529"), ("61111", "61119")],
    "Saudi": [("11564", "11574"), ("12345", "12355"), ("21432", "21442"), ("31311", "31321")],
    "UAE": [("00000", "99999")],
    "Canada": [("M5H", "M5V"), ("K1A", "K1N"), ("V6B", "V6Z"), ("T2P", "T2X")],
}

# ═══════════════════════════════════════════════════════════════
# 💡 نصائح الاستخدام
# ═══════════════════════════════════════════════════════════════

USAGE_TIPS = {
    "USA": {
        "platforms": ["Google Play", "Amazon", "Netflix", "Spotify", "PayPal", "Apple ID", "Hulu", "Disney+"],
        "tips": ["استخدم VPN أمريكي", "جرب مبلغ صغير أولاً ($1-2)", "طابق عنوان الفواتير مع الـ ZIP", "لا تستخدم نفس البطاقة أكثر من 3 مرات", "أضفها لحساب Google Pay أولاً"],
    },
    "UK": {
        "platforms": ["Google Play", "Amazon UK", "Netflix", "Spotify", "Sky Store"],
        "tips": ["استخدم VPN بريطاني", "جيدة للاشتراكات الشهرية", "طابق عنوان بريطاني", "تعمل مع PayPal UK"],
    },
    "France": {
        "platforms": ["Google Play", "Amazon FR", "Cdiscount", "Fnac"],
        "tips": ["استخدم VPN فرنسي", "تعمل للتطبيقات والاشتراكات", "طابق العنوان الفرنسي"],
    },
    "Germany": {
        "platforms": ["Google Play", "Amazon DE", "MediaMarkt", "Saturn"],
        "tips": ["استخدم VPN ألماني", "جيدة للاشتراكات الرقمية", "تعمل مع Amazon Germany"],
    },
    "Egypt": {
        "platforms": ["Google Play", "Amazon EG", "Noon", "Talabat"],
        "tips": ["استخدم VPN", "جرب مبلغ صغير أولاً", "تعمل للاشتراكات الرقمية", "أضفها لحساب Google Pay"],
    },
    "Saudi": {
        "platforms": ["Google Play", "Amazon SA", "Jarir", "Salla", "Noon"],
        "tips": ["استخدم VPN", "جيدة للمشتريات الرقمية", "تعمل مع Apple ID Saudi"],
    },
    "UAE": {
        "platforms": ["Google Play", "Amazon AE", "Noon", "Careem", "Deliveroo"],
        "tips": ["استخدم VPN إماراتي", "تعمل للتوصيل والتطبيقات", "جيدة للاشتراكات"],
    },
    "Canada": {
        "platforms": ["Google Play", "Amazon CA", "Canadian Tire", "Best Buy"],
        "tips": ["استخدم VPN كندي", "جيدة للاشتراكات", "تعمل مع PayPal Canada"],
    },
}

# ═══════════════════════════════════════════════════════════════
# 🔢 خوارزميات التوليد والدقة
# ═══════════════════════════════════════════════════════════════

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

