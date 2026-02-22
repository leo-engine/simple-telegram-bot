import telebot
import os
from threading import Thread

TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Hello! Send me any message and I'll echo it back.")

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(message, "/start - Start the bot\n/help - Show this help")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

def main():
    print("Bot starting...")
    bot.infinity_polling()

if __name__ == '__main__':
    main()

