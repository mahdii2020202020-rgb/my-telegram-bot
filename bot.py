import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

# ===== تنظیمات =====
BOT_TOKEN = "9142451887:AAHu1fx6LuNTViCgK-2fqxGUnRwtAqH5jE8"
ADMIN_ID =7914106035

# اگه بدون VPN ارور اتصال میگیری، پروکسی خودت رو اینجا بذار
# مثال برای V2Ray: "socks5://127.0.0.1:10808"
PROXY = ""  # مثال: PROXY = "socks5://127.0.0.1:10808"
# ===================

from telebot import apihelper
if PROXY:
    apihelper.proxy = {'https': PROXY, 'http': PROXY}

bot = telebot.TeleBot(BOT_TOKEN)

def main_keyboard():
    kb = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=False)
    kb.add(KeyboardButton("🔄 شروع مجدد"))
    return kb

@bot.message_handler(commands=['start'])
def start(message):
    print(f"[START] از {message.chat.id} | {message.from_user.first_name}")
    bot.send_message(
        message.chat.id,
        "سلام! 👋\nپیامت رو ناشناس ارسال کن 👇\nمتن، عکس، وویس، فیلم هرچی میخوای بفرست.",
        reply_markup=main_keyboard()
    )

@bot.message_handler(func=lambda m: m.text == "🔄 شروع مجدد")
def restart(message):
    bot.send_message(
        message.chat.id,
        "باشه از اول شروع کنیم 🔄\nپیام جدیدت رو بفرست 👇",
        reply_markup=main_keyboard()
    )

@bot.message_handler(content_types=['text', 'photo', 'video', 'voice', 'document', 'audio', 'sticker', 'contact', 'location', 'video_note'])
def forward_to_admin(message):
    print(f"[MSG] از {message.chat.id} رسید: {message.text or message.content_type}")
    print(f"[CHECK] ADMIN_ID توی کد = {ADMIN_ID}")
    # دکمه شروع مجدد رو فوروارد نکن
    if message.text == "🔄 شروع مجدد":
        return
    # پیام خود ادمین رو فوروارد نکن
    if message.chat.id == ADMIN_ID:
        print("این پیام از خود ادمینه، فوروارد نمیشه. با اکانت دوم تست کن.")
        bot.send_message(message.chat.id, "تو ادمینی، با اکانت دیگه تست کن.")
        return

    user_id = message.from_user.id
    username = f"@{message.from_user.username}" if message.from_user.username else "ندارد"
    name = message.from_user.first_name or ""

    try:
        bot.forward_message(ADMIN_ID, message.chat.id, message.message_id)
        print("فوروارد شد به ادمین")
    except Exception as e:
        print(f"خطا در فوروارد: {e}")
        bot.send_message(message.chat.id, f"⚠️ خطا در ارسال به ادمین: {e}")
        return

    try:
        info = f"👤 فرستنده: {name}\n🆔 آیدی عددی: `{user_id}`\n🔗 یوزرنیم: {username}"
        bot.send_message(ADMIN_ID, info, parse_mode="Markdown")
        print("اطلاعات فرستنده شد به ادمین")
    except Exception as e:
        print(f"خطا در ارسال اطلاعات ادمین: {e}")
        bot.send_message(message.chat.id, f"⚠️ خطا در ارسال به ادمین (ادمین ربات را استارت نکرده یا آیدی اشتباهه): {e}")
        return

    # به کاربر تایید بده + دکمه شروع مجدد رو نشون بده
    bot.send_message(
        message.chat.id,
        "✅ پیامت ناشناس ارسال شد.\nاگه پیام جدید داری بزن روی 🔄 شروع مجدد",
        reply_markup=main_keyboard()
    )

print("ربات روشن شد...")
bot.infinity_polling()
