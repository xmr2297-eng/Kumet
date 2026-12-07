"""የቦቱ ዋና ቅንብሮች (Configuration)።

ሁሉንም ዋና ቅንብሮች (ስም፣ ዋጋ፣ ባንክ፣ ቻናል፣ የተቀባይ ስም፣ የበተን ቀለም)
ኮድ ሳይቀይሩ በ Railway Variables በኩል ማስተካከል ይቻላል።
"""
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE = Path(__file__).parent


def _env_int(name: str, default: int) -> int:
    val = os.getenv(name, "").strip()
    if not val:
        return default
    try:
        return int(val)
    except ValueError:
        return default


def _env_bool(name: str, default: bool = True) -> bool:
    val = os.getenv(name, "").strip().lower()
    if not val:
        return default
    return val not in ("0", "false", "no", "off")


# ከ Railway Variable (BOT_NAME) ይነበባል።
# ባዶ ከሆነ ቦቱ ሲነሳ በራሱ ከ @BotFather የተሰጠውን ስም (first_name) ይወስዳል።
BOT_NAME = os.getenv("BOT_NAME", "").strip() or "Ethio Length"

# የቴሌግራም Bot API 9.4 ባለቀለም በተኖች (primary / success / danger)
# ለማጥፋት Railway Variable ላይ BUTTON_STYLES=0 ያድርጉ።
BUTTON_STYLES_ENABLED = _env_bool("BUTTON_STYLES", True)

# ዋጋዎች (በ Railway Variables መቀየር ይቻላል፤ ወይም በ Web Dashboard በቀጥታ)
_price_books = _env_int("PRICE_BOOKS", 397)
_price_bundle = _env_int("PRICE_BUNDLE", 597)
_price_upgrade = _env_int("PRICE_UPGRADE", max(100, _price_bundle - _price_books))

PRICES = {
    "books": _price_books,        # መጽሐፍ ብቻ ግሩፕ/ቻናል
    "bundle": _price_bundle,      # መጽሐፍ + ቪዲዮ ግሩፕ/ቻናል
    "upgrade": _price_upgrade,    # ወደ ቪዲዮ ግሩፕ ማሳደጊያ
    "gift_books": _price_books,   # ስጦታ (መጽሐፍ ብቻ)
    "gift_bundle": _price_bundle, # ስጦታ (መጽሐፍ + ቪዲዮ)
}

BACKUP_INTERVAL_HOURS = _env_int("BACKUP_INTERVAL_HOURS", 24)
FAST_BONUS_HOURS = _env_int("FAST_BONUS_HOURS", 24)
NIGHTLY_REPORT_HOUR = _env_int("NIGHTLY_REPORT_HOUR", 21)  # 21:00 EAT = ማታ 3:00 ሰዓት

# የባንክ አካውንቶች (Railway ላይ በ \n የተለያዩ መስመሮች ያስገቡ)
_default_accounts = """\
🏦 CBE: 1000658433605 (Fasika Bekele)
📱 Telebirr: 0967507969 (Fasika Bekele)
🏦 Abyssinia: 149004718 (Fasika Bekele)"""

PAYMENT_ACCOUNTS = (
    os.getenv("PAYMENT_ACCOUNTS", "").strip().replace("\\n", "\n")
    or _default_accounts
)

TELEBIRR_PHONE = os.getenv("TELEBIRR_PHONE", "0967507969").strip()
CBE_ACCOUNT = os.getenv("CBE_ACCOUNT", "1000658433605").strip()

OFFER = {
    "am": """\
ሰላም! 👋 ቁመትዎን በተፈጥሯዊ መንገዶች መጨመር ይፈልጋሉ? እነዚህ መጽሐፍት እና የልምምድ ግሩፖች ለእርስዎ የተዘጋጁ ናቸው!

በውስጣቸው ምን ይዘዋል?
🏋️‍♂️ 1. ልምምድ (Exercise): አጥንትንና አከርካሪን የማሳደግ ጥበብ።
🥗 2. አመጋገብ (Diet): ለሰውነት ግንባታ የሚረዱ ምግቦች።
😴 3. እረፍት (Rest): እንቅልፍ ለቁመት እድገት የሚጫወተው ሚና።
🔥 4. ልዩ የልምምድ ግሩፕ: በየቀኑ ክትትል እና ማበረታቻ የሚያገኙበት!

📕 "6 foot 6" (37 ገጾች) + 📗 "5 inches" (69 ገጾች)
📢 በ English፣ በአማርኛ እና በ Afaan Oromoo ተዘጋጅተዋል!

💳 ክፍያ እና አረካከብ፦
📘 መጽሐፎች ብቻ (Private Group)፦ {price} ብር
📘🎬 መጽሐፎች + ቪዲዮ (VIP Group)፦ {price_bundle} ብር

👇 ከታች ጥቅል ይምረጡ፤ ክፍያ እንደፈጸሙ ወደ ትክክለኛው Private ግሩፕ የሚገቡበት ሊንክ ይደርስዎታል።""",
    "en": """\
Hello! 👋 Do you want to increase your height naturally?

What you get inside our Private Groups:
🏋️‍♂️ 1. Exercise & Stretching guides
🥗 2. Affordable Diet plans
😴 3. HGH Sleep optimization
🔥 4. Daily Motivation & Height Tracker!

📕 "6 foot 6" (37 pages) + 📗 "5 inches" (69 pages)
📢 Available in English, Amharic and Afaan Oromoo!

💳 Packages:
📘 Books Group: {price} Birr
📘🎬 Books + Video VIP Group: {price_bundle} Birr

👇 Choose a package below to get your instant group invite link.""",
    "om": """\
Akkam! 👋 Dheerina keessan karaa uumamaan dabaluu barbaadduu?

Keessa Garee Dhuunfaa (Private Group) keenyaa maal qaba?
🏋️‍♂️ 1. Shaakala (Exercise) lafee fi dugugguruu diriirsu
🥗 2. Nyaata (Diet) fi 😴 Boqonnaa (Rest)
🔥 3. Hordoffii guyyaa guyyaa fi jajjabina garee keessatti!

📕 "6 foot 6" (fuula 37) + 📗 "5 inches" (fuula 69)
📢 Afaan Ingiliffaa, Amaaraa fi Afaan Oromootiin qophaa'aniiru!

💳 Kaffaltii:
📘 Kitaabota qofa (Private Group): Birr {price}
📘🎬 Kitaabota + Viidiyoo (VIP Group): Birr {price_bundle}

👇 Paakeejii armaan gadii filadhaa.""",
}

# Private ቻናሎች / ግሩፖች (ከ Railway Variables)
_books_ch = _env_int("BOOKS_CHANNEL_ID", 0)
_bundle_ch = _env_int("BUNDLE_CHANNEL_ID", 0)
CHANNELS = {
    "books": _books_ch,
    "bundle": _bundle_ch,
    "upgrade": _bundle_ch,
}
INVITE_HOURS = _env_int("INVITE_HOURS", 24)

# የሚዲያ ፋይሎች (አማራጭ)
INTRO_VIDEO = BASE / "media" / "intro.mp4"
if not INTRO_VIDEO.exists() and (BASE / "intro.mp4").exists():
    INTRO_VIDEO = BASE / "intro.mp4"

INTRO_VIDEO_DURATION = 179
INTRO_VIDEO_WIDTH = 568
INTRO_VIDEO_HEIGHT = 320
TESTIMONIAL_DIR = BASE / "media" / "testimonials"

SAMPLE_VIDEO = BASE / "media" / "sample.mp4"
if not SAMPLE_VIDEO.exists() and (BASE / "sample.mp4").exists():
    SAMPLE_VIDEO = BASE / "sample.mp4"

SAMPLE_PDF = BASE / "media" / "sample.pdf"
if not SAMPLE_PDF.exists() and (BASE / "sample.pdf").exists():
    SAMPLE_PDF = BASE / "sample.pdf"

PAY_VOICE_NOTES = {
    "am": BASE / "media" / "pay_voice_am.ogg",
    "om": BASE / "media" / "pay_voice_om.ogg",
    "en": BASE / "media" / "pay_voice_en.ogg",
}

TESTIMONIALS = {"am": [], "om": [], "en": []}

# ለ OCR የተቀባይ ስሞች ፍተሻ (Railway ላይ በኮማ ይለዩ፦ RECEIVER_NAMES=Fasika,Abebe)
_env_receivers = os.getenv("RECEIVER_NAMES", "").strip()
RECEIVER_NAMES = (
    [n.strip() for n in _env_receivers.split(",") if n.strip()]
    if _env_receivers
    else ["Fasika"]
)

REMINDER_MINUTES = _env_int("REMINDER_MINUTES", 10)
NAG_MINUTES = _env_int("NAG_MINUTES", 15)
BACKGROUND_INTERVAL = _env_int("BACKGROUND_INTERVAL", 60)
MAX_PENDING_PER_USER = _env_int("MAX_PENDING_PER_USER", 3)
DUP_MAX_BLOCKS = _env_int("DUP_MAX_BLOCKS", 6)
FOLLOWUP_HOURS = (0.25, 6.0, 24.0)
FOLLOWUP_RESET_HOURS = 48.0
