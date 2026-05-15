import telebot
import os
from dotenv import load_dotenv
from telebot import types

load_dotenv()

TOKEN = os.getenv('TOKEN')
bot = telebot.TeleBot(TOKEN)
if not TOKEN:
    print('token not found')
    exit()

@bot.message_handler(commands=['register'])
def ask_phone(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    
    phone_button = types.KeyboardButton(text="Поділитися номером телефону", request_contact=True)
    
    markup.add(phone_button)
    
    bot.send_message(
        message.chat.id, 
        "Для реєстрації в системі натисніть кнопку нижче:", 
        reply_markup=markup
    )



@bot.message_handler(content_types=['contact'])
def handle_contact(message):
    if message.contact is not None:
        phone = message.contact.phone_number
        first_name = message.contact.first_name
        
        bot.send_message(
            message.chat.id, 
            f"Дякуємо, {first_name}! Ваш номер `{phone}` успішно зареєстровано",
            parse_mode="Markdown"
        )


if __name__  == "__main__":
    print('Bot is running...')
    bot.infinity_polling()

