import telebot

TOKEN = "9287365531:AAEwWMRFrHN8EmXINalOKwJzPDnaRCaUaHM"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "Welcome to Quotex OTC Chart Bot! 🤖\n"
        "Bot is running successfully.\n"
        "Use /help to see commands."
    )

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(
        message,
        "Quotex OTC Bot Commands:\n"
        "/start - Start bot\n"
        "/help - Help"
    )

print("Bot is running...")
bot.infinity_polling()
