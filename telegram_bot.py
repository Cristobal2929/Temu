import telegram
import asyncio
import os
from dotenv import load_dotenv
import random

# Carga las variables de tu archivo .env
load_dotenv()

# Configura tu token de bot y el chat_id del canal
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHANNEL_ID = os.getenv("TELEGRAM_CHANNEL_ID")
LANDING_URL = os.getenv("LANDING_URL")

# Variaciones de mensajes para evitar ser detectado como spam
messages = [
    f"""
    🎁 **¡NUEVA OFERTA EXCLUSIVA!** 🎁

    **Gana hasta 500€** en cupones para comprar lo que quieras en **TEMU**.

    ✅ 100% GRATIS
    ✅ Rápido y seguro

    ¡Participa ahora y no te lo pierdas!
    👉 {LANDING_URL}
    """,
    f"""
    🔥 **¡OFERTÓN! CUPONES GRATIS EN TEMU** 🔥

    ¿Quieres conseguir hasta 500€ para tus compras en TEMU?

    Te traemos un truco para que participes en su programa de recompensas.

    ¡Es por tiempo limitado!
    👉 {LANDING_URL}
    """,
    f"""
    💰 **TEMU REGALA CUPONES DE 500€** 💰

    ¡Sí, has leído bien! Participa en este evento especial y podrías ganar vales para gastar en tu tienda favorita.

    1. Entra en el enlace de la oferta.
    2. Completa los pasos.
    3. ¡Gana!

    Únete a los miles de personas que ya están ganando.
    👉 {LANDING_URL}
    """
]

async def send_random_message():
    if not BOT_TOKEN or not CHANNEL_ID:
        print("Error: El TOKEN o el ID del canal de Telegram no están configurados en el archivo .env.")
        return

    bot = telegram.Bot(token=BOT_TOKEN)
    message_to_send = random.choice(messages)
    try:
        await bot.send_message(chat_id=CHANNEL_ID, text=message_to_send, parse_mode='Markdown')
        print("Mensaje enviado a Telegram correctamente.")
    except Exception as e:
        print(f"Error al enviar mensaje a Telegram: {e}")

if __name__ == "__main__":
    asyncio.run(send_random_message())

