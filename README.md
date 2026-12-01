# 🤖 Telegram Group Management Bot

**Telegram Group Management Bot** — Python va Aiogram 3 yordamida yaratilgan Telegram guruhlarini boshqarish boti.

Bot administratorlarga guruh a'zolarini boshqarish, yozish huquqlarini cheklash, foydalanuvchilarni ban qilish va guruh ma'lumotlarini o'zgartirish imkonini beradi.

---

## ✨ Imkoniyatlari

- Foydalanuvchini vaqtincha cheklash (Read Only).
- Foydalanuvchining yozish huquqini tiklash (Unrestrict).
- Foydalanuvchini guruhdan ban qilish.
- Foydalanuvchining ban holatini bekor qilish (Unban).
- Guruh rasmini o'zgartirish.
- Guruh nomini o'zgartirish.
- Guruh tavsifini o'zgartirish.
- `/`, `!`, `#` prefikslari orqali komandalarni yuborish.
- Boshqaruv komandalaridan faqat guruh administratorlari foydalanishi.

---

## 🛠 Texnologiyalar

- Python 3.14
- Aiogram 3
- Telegram Bot API
- Docker
- Docker Compose

---

## 📁 Loyiha tuzilishi

```text
groupBot/
├── filters/
├── handlers/
├── keyboards/
├── middlewares/
├── data/
├── app.py
├── loader.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
├── .env.example
└── README.md
```

---

# ⚙️ O'rnatish va ishga tushirish

Loyihani ikki xil usulda ishga tushirish mumkin:

1. Python virtual environment orqali.
2. Docker orqali.

## 1. Repository'ni yuklab olish

Terminalni oching va quyidagi komandalarni bajaring:

```bash
git clone YOUR_REPOSITORY_URL
```

Loyiha papkasiga o'ting:

```bash
cd groupBot
```

## 2. Virtual environment yaratish

Python virtual muhitini yarating:

```bash
python3 -m venv .venv
```

Virtual muhitni faollashtiring:

```bash
source .venv/bin/activate
```

Faollashgandan keyin terminal boshida `(.venv)` yozuvi paydo bo'ladi.

## 3. Kerakli kutubxonalarni o'rnatish

```bash
pip install -r requirements.txt
```

Bu komanda loyihaga kerakli barcha Python kutubxonalarini o'rnatadi.

## 4. Environment variables sozlash

Bot ishlashi uchun `.env` faylini yaratish kerak.

Avval `.env.example` faylidan nusxa oling:

```bash
cp .env.example .env
```

Endi `.env` faylini oching:

```bash
nano .env
```

Fayl ichidagi qiymatlarni o'zingizning ma'lumotlaringiz bilan to'ldiring:

```env
# Telegram Bot Configuration
BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN

# Admin Configuration
ADMINS=YOUR_TELEGRAM_ID

# Server Configuration
ip=localhost

# Channel Configuration
CHANNELS=
```

### Environment variables izohi

| O'zgaruvchi | Vazifasi |
|---|---|
| `BOT_TOKEN` | BotFather orqali olingan Telegram bot tokeni |
| `ADMINS` | Bot administratorlarining Telegram ID'lari |
| `ip` | Server IP manzili yoki hostname |
| `CHANNELS` | Kanal ID'lari |

**Eslatma:**
- `BOT_TOKEN` qiymatini Telegram'dagi `@BotFather` orqali olishingiz mumkin.
- `ADMINS` qiymatiga o'zingizning Telegram ID'ingizni yozing.
- Bir nechta administrator ID'si bo'lsa, vergul bilan ajrating.
- `CHANNELS` uchun ham bir nechta ID'ni vergul bilan ajratish mumkin.
- Agar kanallar ishlatilmasa, qiymatni bo'sh qoldiring.

Faylni saqlash uchun `Ctrl + O`, `Enter`, so'ng `Ctrl + X` tugmalarini bosing.

## 5. Botni ishga tushirish

Barcha sozlamalar tayyor bo'lgach:

```bash
python app.py
```

Agar xatolik bo'lmasa, bot ishga tushadi.

---

# 🐳 Docker orqali ishga tushirish

Docker orqali ishga tushirish uchun kompyuteringizda Docker va Docker Compose o'rnatilgan bo'lishi kerak.

`.env` fayli yuqoridagi tartibda yaratilgan va sozlangan bo'lishi kerak.

## 1. Docker image yaratish va botni ishga tushirish

```bash
docker compose up -d --build
```

Ushbu komanda:

- `Dockerfile` asosida image yaratadi.
- Kerakli kutubxonalarni o'rnatadi.
- Container yaratadi.
- Botni background rejimida ishga tushiradi.

## 2. Container holatini tekshirish

```bash
docker compose ps
```

## 3. Bot loglarini ko'rish

```bash
docker compose logs -f
```

Loglarni kuzatishni to'xtatish uchun `Ctrl + C` bosing. Bu container'ni to'xtatmaydi.

## 4. Botni qayta ishga tushirish

```bash
docker compose restart
```

## 5. Botni to'xtatish

```bash
docker compose stop
```

## 6. Container va network'larni o'chirish

```bash
docker compose down
```

## 7. Yangi o'zgarishlardan keyin qayta build qilish

```bash
docker compose up -d --build
```

---

# 🤖 Bot komandalaridan foydalanish

Komandalarni ishlatish uchun guruhdagi tegishli foydalanuvchi xabariga reply qilish kerak.

| Komanda | Vazifasi |
|---|---|
| `/ro 10 Spam` | Foydalanuvchini 10 daqiqaga cheklash |
| `/unro` | Foydalanuvchining cheklovini olib tashlash |
| `/ban` | Foydalanuvchini guruhdan ban qilish |
| `/unban` | Foydalanuvchining ban holatini bekor qilish |
| `/update_photo` | Guruh rasmini o'zgartirish |
| `/update_title` | Guruh nomini o'zgartirish |
| `/set_description` | Guruh tavsifini o'zgartirish |

### Qo'shimcha prefikslar

Komandalarni uch xil prefiks bilan yuborish mumkin:

- `/` — `/ban`
- `!` — `!ban`
- `#` — `#ban`

Masalan:

```text
/ro 10 Spam
!ro 10 Spam
#ro 10 Spam
```

---

# 🔐 Bot uchun kerakli ruxsatlar

Botni Telegram guruhiga administrator qilib qo'shing va quyidagi huquqlarni bering:

| Ruxsat | Vazifasi |
|---|---|
| Delete messages | Xabarlarni o'chirish |
| Restrict members | Foydalanuvchilarni cheklash |
| Ban users | Foydalanuvchilarni ban qilish |
| Change group info | Guruh ma'lumotlarini o'zgartirish |

**Eslatma:** Foydalanuvchilarni cheklash va ban qilish uchun guruh supergroup formatida bo'lishi kerak.

---

# 🔒 Xavfsizlik

- `.env` faylini GitHub'ga yuklamang.
- `BOT_TOKEN` qiymatini hech kimga oshkor qilmang.
- `.env.example` faylida haqiqiy token yoki maxfiy ma'lumotlarni saqlamang.
- Virtual environment va vaqtinchalik fayllarni repository'ga qo'shmang.
- `.gitignore` va `.dockerignore` fayllaridan foydalaning.

---

## 👨‍💻 Muallif

**Python Backend Developer**