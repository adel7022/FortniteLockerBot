import telebot
import time

TOKEN = "9238599851:AAEf5tbJFhrQG_Ho0Rn-Zsm4kSXZNHSMML0"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🎮 أهلاً بك في Fortnite Locker!")

@bot.message_handler(func=lambda m: True)
def locker(message):
    bot.reply_to(
        message,
        f"اسم الحساب: {message.text}\n\nلا يمكن جلب خزانة الحساب بالاسم وحده."
    )

bot.remove_webhook()
time.sleep(2)
bot.infinity_polling(skip_pending=True)
