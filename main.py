import telebot
import requests
import io
from PIL import Image, ImageDraw

TOKEN = "import telebot
import requests
import io
from PIL import Image, ImageDraw

TOKEN = "import telebot
import requests
import io
from PIL import Image, ImageDraw

TOKEN = "9238599851:AAEf5tbJFhrQG_Ho0Rn-Zsm4kSXZNHSMML0"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🎮 أرسل اسم حساب Fortnite.")

@bot.message_handler(func=lambda m: True)
def locker(message):
    bot.reply_to(
        message,
        "وصلني اسم الحساب: " + message.text +
        "\n\nلا يمكن قراءة خزانة الحساب بالاسم وحده. نحتاج بيانات السكنات أولاً."
    )

bot.infinity_polling()"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🎮 أرسل اسم حساب Fortnite.")

@bot.message_handler(func=lambda m: True)
def locker(message):
    bot.reply_to(
        message,
        "وصلني اسم الحساب: " + message.text +
        "\n\nلا يمكن قراءة خزانة الحساب بالاسم وحده. نحتاج بيانات السكنات أولاً."
    )

bot.infinity_polling()"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🎮 أرسل اسم حساب Fortnite.")

@bot.message_handler(func=lambda m: True)
def locker(message):
    bot.reply_to(
        message,
        "وصلني اسم الحساب: " + message.text +
        "\n\nلا يمكن قراءة خزانة الحساب بالاسم وحده. نحتاج بيانات السكنات أولاً."
    )

bot.infinity_polling()
