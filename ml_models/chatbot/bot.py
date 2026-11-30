
import os
import telebot

# Obtener el token desde una variable de entorno
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not TOKEN:
    raise ValueError("No se encontró el token del bot.")

# Inicializar el bot
bot = telebot.TeleBot(TOKEN)


# Respuesta al comando /start y /help
@bot.message_handler(commands=['start', 'help'])
def enviar_bienvenida(message):
    bot.reply_to(
        message,
        "Hola, soy un chatbot programado en Python. ¿En qué puedo ayudarte?"
    )


# Respuesta a mensajes de texto
@bot.message_handler(content_types=['text'])
def responder_texto(message):
    texto_recibido = message.text

    respuesta = (
        f"Dijiste: '{texto_recibido}'. "
        "¡Mensaje recibido correctamente!"
    )

    bot.reply_to(message, respuesta)


# Iniciar el chatbot
if __name__ == '__main__':
    print("Iniciando el chatbot de Telegram...")
    bot.infinity_polling()
