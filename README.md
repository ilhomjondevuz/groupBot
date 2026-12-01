# Telegram Group Management Bot

Aiogram 3 yordamida Python dasturlash tilida yaratilgan Telegram guruhlarini boshqarish boti.

Bot administratorlarga guruh a'zolarini boshqarish, ularning yozish huquqlarini cheklash va guruh ma'lumotlarini o'zgartirish imkonini beradi.

## ✨ Imkoniyatlari

- Foydalanuvchini vaqtincha cheklash (Read Only).
- Foydalanuvchining yozish huquqini tiklash (Unrestrict).
- Foydalanuvchini guruhdan ban qilish.
- Foydalanuvchining ban holatini bekor qilish (Unban).
- Guruh rasmini o'zgartirish.
- Guruh nomini o'zgartirish.
- Guruh tavsifini o'zgartirish.
- `/`, `!`, `#` prefikslari orqali komandalarni yuborish.
- Faqat guruh administratorlari uchun mo'ljallangan boshqaruv komandalaridan foydalanish.

## 🛠 Texnologiyalar

- Python 3.14
- Aiogram 3
- Telegram Bot API
- Docker
- Docker Compose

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

## ⚙️ O'rnatish

### 1. Repository'ni yuklab olish

```bash
git clone YOUR_REPOSITORY_URL
cd groupBot
```

### 2. Virtual environment yaratish

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Kutubxonalarni o'rnatish

```bash
pip install -r requirements.txt
```

### 4. Environment variables sozlash

`.env.example` faylidan `.env` faylini yarating:

```bash
cp .env.example .env
```

`.env` faylini ochib, kerakli qiymatlarni kiriting:

```env
BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
ADMINS=85
ip=localhost
CHANNELS=
```

**O'zgaruvchilar:**

| O'zgaruvchi | Vazifasi |
|---|---|
| `BOT_TOKEN` | Telegram bot tokeni |
| `ADMINS` | Bot administratorlarining Telegram ID'lari |
| `ip` | Loyiha uchun IP yoki host qiymati |
| `CHANNELS` | Kanal ID'lari |

Bir nechta administrator yoki kanal ID'si kerak bo'lsa, ularni vergul bilan ajrating.

### 5. Botni ishga tushirish

```bash
python app.py
```

## 🐳 Docker orqali ishga tushirish

Docker va Docker Compose o'rnatilgan bo'lishi kerak.

### Image yaratish va botni ishga tushirish

```bash
docker compose up -d --build
```

### Loglarni ko'rish

```bash
docker compose logs -f
```

### Botni to'xtatish

```bash
docker compose down
```

### Botni qayta ishga tushirish

```bash
docker compose restart
```

## 🤖 Bot komandalaridan foydalanish

Komandalarni yuborish uchun guruhdagi tegishli xabarga reply qilish kerak.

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

- `/` — masalan, `/ban`
- `!` — masalan, `!ban`
- `#` — masalan, `#ban`

Masalan:

```text
/ro 10 Spam
!ro 10 Spam
#ro 10 Spam
```

## 🔐 Bot uchun kerakli ruxsatlar

Botni guruhga administrator qilib qo'shing va quyidagi huquqlarni bering:

- Delete messages — xabarlarni o'chirish.
- Restrict members — foydalanuvchilarni cheklash.
- Ban users — foydalanuvchilarni ban qilish.
- Change group info — guruh ma'lumotlarini o'zgartirish.

**Eslatma:** Foydalanuvchilarni cheklash va ban qilish uchun guruh supergroup formatida bo'lishi kerak.

## 🔒 Xavfsizlik

- `.env` faylini GitHub'ga yuklamang.
- `BOT_TOKEN` qiymatini hech kimga oshkor qilmang.
- `.env.example` faylida haqiqiy token yoki maxfiy ma'lumotlarni saqlamang.

## 👨‍💻 Muallif

**Python Backend Developer**