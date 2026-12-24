import random
import re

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
]

FIRST_NAMES = ["James", "John", "Robert", "Michael", "Emma", "Olivia", "Sarah", "Ahmed", "Omar", "Fatima"]

LAST_NAMES = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Wilson", "Anderson"]

USAGE_TIPS = {}
USAGE_TIPS["USA"] = {"platforms": ["Google Play", "Amazon", "Netflix"], "tips": ["Use VPN USA", "Try small amount", "Match address"]}
USAGE_TIPS["UK"] = {"platforms": ["Google Play", "Amazon UK"], "tips": ["Use VPN UK", "Good for subs"]}
USAGE_TIPS["France"] = {"platforms": ["Google Play", "Amazon FR"], "tips": ["Use VPN France"]}
USAGE_TIPS["Germany"] = {"platforms": ["Google Play", "Amazon DE"], "tips": ["Use VPN Germany"]}
USAGE_TIPS["Egypt"] = {"platforms": ["Google Play", "Noon"], "tips": ["No VPN needed"]}
USAGE_TIPS["Saudi"] = {"platforms": ["Google Play", "Noon SA"], "tips": ["No VPN needed"]}
USAGE_TIPS["UAE"] = {"platforms": ["Google Play", "Noon AE"], "tips": ["No VPN needed"]}
USAGE_TIPS["Canada"] = {"platforms": ["Google Play", "Amazon CA"], "tips": ["Use VPN Canada"]}


def luhn_check(card_number):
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


def generate_card(bin_prefix):
    bin_info = BIN_DATABASE.get(bin_prefix, {})
    number = bin_prefix
    while len(number) < 15:
        number += str(random.randint(0, 9))
    digits = [int(d) for d in number]
    total = 0
    for i, d in enumerate(reversed(digits)):
        if i % 2 == 0:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    check_digit = (10 - (total % 10