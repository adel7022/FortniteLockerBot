
import os
import telebot

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "أهلاً بك في Fortnite Locker Bot 🎮\nأرسل اسم حساب Epic Games للبدء."
    )

@bot.message_handler(func=lambda message: True)
def username(message):
    bot.reply_to(
        message,
        "تم استلام اسم الحساب: " + message.text +
        "\nسيتم ربط خدمة بيانات فورتنايت لاحقاً."
    )


bot.remove_webhook()
import time
time.sleep(2)
bot.infinity_polling(skip_pending=True)
