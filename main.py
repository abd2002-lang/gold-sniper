
import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "🐺 GOLD SNIPER\n\n"
        "اهلاً بك في بوت إشارات الذهب XAUUSD\n"
        "⏳ الفريم: M5\n"
        "🛡 المخاطرة المستهدفة: 0.5%\n\n"
        "حالة البوت: متصل تجريبياً\n"
        "إشارات التداول: قيد التجهيز"
    )

@bot.message_handler(commands=["status"])
def status(message):
    bot.reply_to(message, "البوت يعمل تجريبياً ✅")

bot.infinity_polling()
