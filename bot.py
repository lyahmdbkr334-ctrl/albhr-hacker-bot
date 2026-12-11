
import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("🔍 فحص المواقع", callback_data="sites"),
        InlineKeyboardButton("🌐 تحليل IP", callback_data="ip"),
        InlineKeyboardButton("🛡️ كشف الروابط", callback_data="links"),
        InlineKeyboardButton("🔐 حماية الحسابات", callback_data="security")
    )
    bot.send_message(
        message.chat.id,
        "مرحباً بك في أبومحمد البحر HACKER BOT 🤖\n\nاختر الخدمة:",
        reply_markup=keyboard
    )

@bot.callback_query_handler(func=lambda call: True)
def callbacks(call):
    messages = {
        "sites": "أرسل رابط موقع تملكه أو لديك إذن بفحصه.",
        "ip": "أرسل عنوان IP عاماً لتحليله.",
        "links": "أرسل الرابط للتحقق من مؤشرات الاحتيال.",
        "security": "🔐 استخدم كلمة مرور قوية وفعل التحقق بخطوتين."
    }
    bot.answer_callback_query(call.id)
    bot.send_message(call.message.chat.id, messages.get(call.data, "اختر خدمة من القائمة."))

bot.infinity_polling()
