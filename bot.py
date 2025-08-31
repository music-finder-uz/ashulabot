import telebot

TOKEN = "8405277401:AAHA09Qncd2xBcZohX4b_syKW_WUW22HIoA"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Assalomu alaykum 🎵 Men AshulaFinder botman!")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"Siz yozdingiz: {message.text}")

bot.polling()
