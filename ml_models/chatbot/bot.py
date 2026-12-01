import os
import telebot

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not TOKEN:
    raise ValueError("No se encontró el token del bot.")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'help'])
def enviar_bienvenida(message):
    bot.reply_to(
        message,
        "Hola, soy un chatbot programado en Python. ¿En qué puedo ayudarte?"
    )

@bot.message_handler(content_types=['text'])
def responder_texto(message):
    respuesta = (
        f"Dijiste: '{message.text}'. "
        "¡Mensaje recibido correctamente!"
    )
    bot.reply_to(message, respuesta)

if __name__ == '__main__':
    print("Iniciando el chatbot de Telegram...")
    bot.infinity_polling()
