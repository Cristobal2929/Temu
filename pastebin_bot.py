import requests
import os
from dotenv import load_dotenv
import random

# Carga las variables de tu archivo .env
load_dotenv()

# Tu clave de API de Pastebin
PASTEBIN_API_KEY = os.getenv("PASTEBIN_API_KEY")
LANDING_URL = os.getenv("LANDING_URL")

# Variaciones de artículos para Pastebin
articles = [
    {
        "title": "Cómo conseguir cupones gratis de 500€ en Temu",
        "content": f"""
        ¿Quieres conseguir hasta 500€ para gastar en TEMU?

        Participa en el sorteo más grande del año. Es 100% gratis y solo necesitas un móvil con la app de TEMU.

        1. Entra en este enlace: {LANDING_URL}
        2. Sigue las instrucciones y ¡listo!

        No pierdas esta oportunidad. ¡Participa ahora!
        """
    },
    {
        "title": "Truco para ganar vales de compra en Temu gratis",
        "content": f"""
        ¿Sabías que puedes ganar vales de compra de hasta 500€ para usar en TEMU?

        Solo tienes que seguir estos sencillos pasos:

        1. Entra al enlace de la oferta: {LANDING_URL}
        2. Regístrate en el evento especial.
        3. Recibe tus cupones.

        Es una promoción por tiempo limitado, ¡aprovecha!
        """
    },
    {
        "title": "Gana dinero en Temu: vales de 500€",
        "content": f"""
        Descubre cómo ganar recompensas en TEMU y conseguir vales de 500€ para tus compras.

        Sigue los pasos en el siguiente enlace y participa de forma gratuita:

        👉 {LANDING_URL}

        ¡Empieza a ganar hoy mismo!
        """
    }
]

def post_to_pastebin():
    if not PASTEBIN_API_KEY:
        print("Error: La clave de la API de Pastebin no está configurada en el archivo .env.")
        return

    article_to_post = random.choice(articles)
    url = 'https://pastebin.com/api/api_post.php'
    data = {
        'api_dev_key': PASTEBIN_API_KEY,
        'api_option': 'paste',
        'api_paste_code': article_to_post["content"],
        'api_paste_name': article_to_post["title"],
        'api_paste_private': '1' # 0=Public, 1=Unlisted, 2=Private
    }
    response = requests.post(url, data=data)
    if response.status_code == 200:
        print(f"Artículo subido a Pastebin. URL: {response.text}")
    else:
        print(f"Error al subir a Pastebin. Código: {response.status_code}")
        print(f"Respuesta: {response.text}")

if __name__ == "__main__":
    post_to_pastebin()

