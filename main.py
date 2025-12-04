
import telebot
from telebot import types
import json
import os

BOT_TOKEN = '8214000709:AAHTMB2G-rREOQ2U3YLMA8hRpL7WZzFrAJ4'
bot = telebot.TeleBot(BOT_TOKEN)

MOVIES_FILE = 'movies_data.json'

default_movies = {
    "KN001": {
        "title": "Titanik (O'zgartirilgan nom)",
        "year": "1997",
        "genre": "Drama, Romantika",
        "description": "Kemada sodir bo'lgan sevgi va fojia haqida",
        "file_id": None,
        "file_url": None
    },
    "KN002": {
        "title": "Avatar (Yangi versiya nom)",
        "year": "2009",
        "genre": "Fantastika, Sarguzasht",
        "description": "Pandora sayyorasidagi hayot haqida",
        "file_id": None,
        "file_url": None
    },
    "KN": {
        "title": "Taksi 1 — Qayta nomlangan",
        "year": "2009",
        "genre": "Komediya",
        "description": "Marsel palitsiyasi xangomalari",
        "file_id": "BAACAgQAAxkBAAMsaPe2xnmCTth49T8ZJIxgsIwNerEAAi4JAAJSWnhRoXAevbMgOV82BA",
        "file_url": None
    },
    "KN003": {
        "title": "Dengiz Ahlisi — Multfilm (Yangi nom)",
        "year": "2004",
        "genre": "Multfilm",
        "description": "Tili: O'zbek tilida tarjima qilingan",
        "file_id": "BAACAgEAAxkBAAMOaPmnQj-hQx4cX4Ic_ZfIDPCvXcMAAhEPAALEwvFGAjb-D2BXZrc2BA",
        "file_url": None
    },
    "KN004": {
        "title": "Bazz — Yorqin Yulduz (Qayta nom berilgan)",
        "year": "2005",
        "genre": "Multfilm",
        "description": "Kosmik sarguzashtlar haqida multfilm",
        "file_id": "BAACAgQAAxkBAAMIaPmo-mYi2XN6AUO0dwnsRFasstkAAk8NAAIIaUlQDVU4_ktVyrc2BA",
        "file_url": None
    },
    "KN005": {
        "title": "Yengilmas Gvardiya — Yangi nom",
        "year": "2017",
        "genre": "Jangari",
        "description": "O'zbek tiliga dublyaj qilingan jangari film",
        "file_id": "BAACAgEAAxkBAAMVaPmqBChl82DzMnTXdkoSBzUguWEAAsIAA1b-gERvy1RWU7FVJjYE",
        "file_url": None
    },
    "KN006": {
        "title": "Jinoyatchi, Politsiyachi va Iblis (Yangilangan)",
        "year": "2020",
        "genre": "Jangari",
        "description": "Janubiy Koreya trillerni o'zbek tilida",
        "file_id": "BAACAgIAAxkBAAMeaPmqV0xt7lLC5kUUiYAoPmh9YhwAAldKAAJtJ2lLe0xHzTJBbyE2BA",
        "file_url": None
    }
}

def load_movies():
    if os.path.exists(MOVIES_FILE):
        with open(MOVIES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        save_movies(default_movies)
        return default_movies

def save_movies(movies):
    with open(MOVIES_FILE, 'w', encoding='utf-8') as f:
        json.dump(movies, f, ensure_ascii=False, indent=4)

movies_db = load_movies()
ADMIN_ID = 6585176833

@bot.message_handler(commands=['start'])
def send_welcome(message):
    text = """
🎬 *KinoBotga xush kelibsiz!*

Kino kodini yuboring — men sizga kinoni topib beraman.

Masalan: KN001

📌 Buyruqlar:
• /list – Barcha kinolar
• /help – Yordam
"""
    if message.from_user.id == ADMIN_ID:
        text += "👨‍💼 Admin buyruqlari:\n• /addmovie – Kino qo‘shish"
    bot.reply_to(message, text, parse_mode="Markdown")

@bot.message_handler(commands=['help'])
def send_help(message):
    text = """
📖 *Yordam bo‘limi*

1️⃣ Kino kodini kiriting (masalan: KN001)  
2️⃣ Kino ma'lumotlari chiqadi  
3️⃣ “📥 Yuklab olish” tugmasini bosing  

🔍 /list — barcha kinolar ro'yxati
"""
    bot.reply_to(message, text, parse_mode="Markdown")

@bot.message_handler(commands=['list'])
def list_movies(message):
    if not movies_db:
        bot.reply_to(message, "❌ Kinolar bazasi bo'sh")
        return
    text = "🎞 *Mavjud kinolar ro'yxati:*\n\n"
    for code, movie in movies_db.items():
        status = "✅" if movie.get("file_id") else "⏳"
        text += f"{status} {code} — *{movie['title']}* ({movie['year']})\n"
    bot.reply_to(message, text, parse_mode="Markdown")

@bot.message_handler(commands=['addmovie'])
def add_movie_start(message):
    if message.from_user.id != ADMIN_ID:
        bot.reply_to(message, "❌ Siz admin emassiz!")
        return
    msg = bot.reply_to(message,
"""
📝 *Yangi kino qo'shish formati:*

Mardonbek Saksonboyev, [02.12.2025 19:37]
KOD | NOM | YIL | JANR | TAVSIF

Misol:
KN010 | Terminator | 1991 | Jangari | Mashhur fantastik kino

Keyin kino videosini yuboring.
""", parse_mode="Markdown")
    bot.register_next_step_handler(msg, process_movie_info)

def process_movie_info(message):
    parts = message.text.split('|')
    if len(parts) != 5:
        bot.reply_to(message, "❌ Format noto'g'ri. /addmovie qaytadan kiriting.")
        return
    code, title, year, genre, description = [p.strip() for p in parts]
    temp = {"code": code, "title": title, "year": year, "genre": genre, "description": description}
    msg = bot.reply_to(message, f"✅ Ma'lumotlar qabul qilindi!\nEndi *{title}* videosini yuboring.", parse_mode="Markdown")
    bot.register_next_step_handler(msg, lambda m: process_movie_file(m, temp))

def process_movie_file(message, temp):
    if message.content_type != 'video':
        bot.reply_to(message, "❌ Video yuborilmadi. Faqat video yuboring!")
        return
    file_id = message.video.file_id
    movies_db[temp['code']] = {
        "title": temp['title'],
        "year": temp['year'],
        "genre": temp['genre'],
        "description": temp['description'],
        "file_id": file_id,
        "file_url": None
    }
    save_movies(movies_db)
    bot.reply_to(message, f"🎉 *Kino muvaffaqiyatli qo'shildi!*\n🎬 Nomi: *{temp['title']}*\n🔢 Kod: {temp['code']}", parse_mode="Markdown")

@bot.message_handler(func=lambda m: True)
def handle_code(message):
    code = message.text.strip()
    if code not in movies_db:
        bot.reply_to(message, f"❌ Kod topilmadi: {code}")
        return
    movie = movies_db[code]
    text = f"🎬 *{movie['title']}*\n📅 Yili: {movie['year']}\n🎭 Janr: {movie['genre']}\n📝 Tavsif: {movie['description']}\n🔢 Kod: {code}"
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("📥 Yuklab olish", callback_data=f"download_{code}"))
    bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode="Markdown")

@bot.callback_query_handler(func=lambda c: c.data.startswith("download_"))
def handle_download(call):
    code = call.data.split("_")[1]
    movie = movies_db.get(code)
    if not movie:
        bot.answer_callback_query(call.id, "❌ Kino topilmadi!", show_alert=True)
        return
    if movie['file_id']:
        bot.send_video(call.message.chat.id, movie['file_id'], caption=f"🎬 {movie['title']}")
    else:
        bot.send_message(call.message.chat.id, "❌ Video mavjud emas.")

if __name__  ==   "__main__":
    print("🚀 Bot ishga tushdi...")
    print(f"🎞 Kinolar soni: {len(movies_db)} ta")
    bot.polling(none_stop=True)