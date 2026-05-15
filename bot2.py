import telebot
import random
import os
from telebot import types
from dotenv import load_dotenv

load_dotenv()
bot = telebot.TeleBot(os.getenv('TOKEN'))

user_sym = "❌"
bot_sym = "⭕"

def make_keyboard(b):
    markup = types.InlineKeyboardMarkup()
    buttons = [types.InlineKeyboardButton(text=b[i] if b[i] != " " else "⬜", 
                                         callback_data=f"c_{i}" if b[i] == " " else "clicked") for i in range(9)]
    markup.row(*buttons[0:3])
    markup.row(*buttons[3:6])
    markup.row(*buttons[6:9])
    return markup

@bot.message_handler(commands=['play'])
def start_game(message):
    board = [" "] * 9
    bot.send_message(message.chat.id, "Гра почалася Твій хід:", reply_markup=make_keyboard(board))

@bot.callback_query_handler(func=lambda call: call.data.startswith("c_"))
def handle_click(call):
    board = [btn.text if btn.text != "⬜" else " " for row in call.message.reply_markup.keyboard for btn in row]
    
    idx = int(call.data.split("_")[1])
    board[idx] = user_sym
    
    empty = [i for i, cell in enumerate(board) if cell == " "]
    if empty:
        board[random.choice(empty)] = bot_sym
        
    bot.edit_message_reply_markup(chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=make_keyboard(board))

bot.polling(none_stop=True)