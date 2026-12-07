# የመጽሐፍ መሸጫ ቴሌግራም ቦት (Multi-Bot & Colored Buttons Ready)

አንድ የ GitHub ኮድ ብቻ በመጠቀም በ Railway ላይ የፈለጉትን ያህል ቦቶች በተለያየ ስም፣ ዋጋ እና ባንክ አካውንት deploy ማድረግ ይችላሉ — ኮድ መቀየር አያስፈልግም።

## ዋና አዲስ ማሻሻያዎች
- **ባለቀለም ዘመናዊ በተኖች (Telegram Bot API 9.4):** `primary` (ሰማያዊ)፣ `success` (አረንጓዴ) እና `danger` (ቀይ) ቀለሞች። (`BUTTON_STYLES=0` በማድረግ ማጥፋት ይቻላል።)
- **ተለዋዋጭ የቦት ስም (`BOT_NAME`):** በ Railway Variable የፈለጉትን ስም ይስጡት። ባዶ ከተዉት ቦቱ ሲነሳ በራሱ ከ `@BotFather` የተሰጠውን ስም ይጠቀማል። (በእንኳን ደህና መጡ መልዕክት፣ በ Admin Dashboard፣ በ Web Dashboard፣ በዕለታዊ ሪፖርት እና በ Backup ፋይል ስም ላይ ሁሉ በቀጥታ ይቀየራል።)
- **Web Admin Dashboard (`aiohttp`):** ደረሰኝ ማረጋገጫ፣ ተጠቃሚ ፍለጋ/Ban፣ ጅምላ መልዕክት (Broadcast)፣ SMS auto-verify እና ዋጋ/ባንክ በቀጥታ መቀየሪያ (Reset to Railway Defaults ጨምሮ)።
- **ትክክለኛ HTML ቅርጸት:** በጥሬው ይታዩ የነበሩ `**` ኮኮቦች በሙሉ ወደ ትክክለኛ Bold/Code ተቀይረዋል።
- **ደህንነቱ የተጠበቀ SQLite WAL Backup:** `sqlite3.backup()` በመጠቀም የቅርብ ጊዜ ሽያጮችን ሳይተው ሙሉ backup ይወስዳል።
- **የኢትዮጵያ ሰዓት አቆጣጠር (EAT / UTC+3):** የዛሬ ሽያጭ እና የማታ ሪፖርት በኢትዮጵያ ቀን ይሰላል።

## Railway ላይ የሚሞሉ Variables

| Variable | ምሳሌ / እሴት | ግዴታ? |
|---|---|---|
| `BOT_TOKEN` | ከ `@BotFather` ያገኙት token | አዎ |
| `ADMIN_ID` | የእርስዎ ቴሌግራም numeric ID (ከ `@userinfobot`) | አዎ |
| `DB_PATH` | `/data/bot.db` (Volume Mount Path: `/data`) | አዎ |
| `BOOKS_CHANNEL_ID` | «መጽሐፍ ብቻ» private ቻናል/ግሩፕ ID (`-100...`) | አዎ |
| `BUNDLE_CHANNEL_ID` | «መጽሐፍ + ቪዲዮ» private ቻናል/ግሩፕ ID (`-100...`) | አዎ |
| `BOT_NAME` | `Addis Length` (ባዶ ከሆነ የ `@BotFather` ስም) | አማራጭ |
| `DASHBOARD_PASS` | ለ Web Dashboard የይለፍ ቃል (ነባሪ፦ `ADMIN_ID`) | አማራጭ |
| `BUTTON_STYLES` | `1` (ቀለም አብራ) / `0` (አጥፋ) | አማራጭ |
| `PRICE_BOOKS` | `397` | አማራጭ |
| `PRICE_BUNDLE` | `597` | አማራጭ |
| `PRICE_UPGRADE` | `200` | አማራጭ |
| `PAYMENT_ACCOUNTS` | ባንኮች በ `\n` ተለይተው | አማራጭ |
| `RECEIVER_NAMES` | `Fasika,Abebe` (ለ OCR ፍተሻ) | አማራጭ |
| `INVITE_HOURS` | `24` | አማራጭ |
| `NIGHTLY_REPORT_HOUR` | `21` (ማታ 3:00 EAT) | አማራጭ |
| `BACKUP_INTERVAL_HOURS` | `24` (`0` ለማጥፋት) | አማራጭ |

## አዲስ ቦት እንዴት ይከፈታል? (ያለ ኮድ ለውጥ)
1. `@BotFather` ላይ አዲስ ቦት ይፍጠሩ እና `BOT_TOKEN` ይውሰዱ።
2. Railway ላይ **New Service -> GitHub Repo** ብለው ያንኑ repository ይምረጡ።
3. አዲስ **Volume** ያክሉ (`/data`)።
4. `BOT_TOKEN`፣ `BOT_NAME`፣ `ADMIN_ID`፣ `BOOKS_CHANNEL_ID`፣ `BUNDLE_CHANNEL_ID`፣ `DB_PATH=/data/bot.db` (እና ከፈለጉ `PAYMENT_ACCOUNTS` / `PRICE_*`) ይሙሉ።
5. Web Dashboard ለመክፈት **Settings -> Networking -> Generate Domain** ይጫኑ።

## የአድሚን ትዕዛዞች
- `/admin` (ወይም `/stats` / `/panel`) — ዳሽቦርድ እና የ Web Dashboard ሊንክ
- `/pending` — ያልተረጋገጡ ደረሰኞች
- `/find <ስም / @username / ID>` — ደንበኛ መፈለጊያ፣ ነፃ ግሩፕ መስጫ እና Ban/Unban
- `/users` — የተጠቃሚዎች ዝርዝር
- `/ban <ID>` / `/unban <ID>` — ተጠቃሚ ማገድ / እገዳ ማንሳት
- `/setsample` — ለቪዲዮ/PDF Reply በማድረግ ነፃ ናሙና ማስቀመጥ (`/setsample clear` ለማጥፋት)
- `/broadcast` — ለመልዕክት Reply በማድረግ የጅምላ መልዕክት መላክ
- `/sms <ጽሑፍ>` — የባንክ SMS መመዝገብ (ወይም SMS ወደ ቦቱ Forward ማድረግ)
- `/resend <ትዕዛዝ ቁጥር>` — አዲስ የግሩፕ ሊንክ መላክ
- `/backup` — የዳታቤዝ ባክአፕ (`.db`) ማውረድ
