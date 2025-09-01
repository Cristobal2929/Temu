import pytumblr
import os
from dotenv import load_dotenv

# Carga las variables de tu archivo .env
load_dotenv()

# Credenciales de tu aplicación que ya tienes
TUMBLR_CONSUMER_KEY = os.getenv("TUMBLR_CONSUMER_KEY")
TUMBLR_CONSUMER_SECRET = os.getenv("TUMBLR_CONSUMER_SECRET")

if not TUMBLR_CONSUMER_KEY or not TUMBLR_CONSUMER_SECRET:
    print("Error: Por favor, asegúrate de que las variables TUMBLR_CONSUMER_KEY y TUMBLR_CONSUMER_SECRET están en tu archivo .env")
else:
    # Crear un cliente sin tokens de acceso
    client = pytumblr.TumblrRestClient(
        TUMBLR_CONSUMER_KEY,
        TUMBLR_CONSUMER_SECRET,
        None,
        None
    )

    # Paso 1: Obtener el request token
    print("Obteniendo el request token...")
    request_token = client.get_request_token("oob")

    # Paso 2: Imprimir la URL para autorización
    auth_url = client.get_authorize_url(request_token["oauth_token"])
    print(f"""
    Por favor, abre el siguiente enlace en tu navegador para autorizar tu aplicación:
    {auth_url}
    """)

    # Paso 3: Pedir al usuario el código de verificación (verifier)
    oauth_verifier = input("Pega aquí el código de verificación (verifier) que te da Tumblr: ").strip()

    # Paso 4: Obtener el token de acceso final
    print("Obteniendo el token de acceso...")
    access_token = client.get_access_token(
        request_token["oauth_token"],
        request_token["oauth_token_secret"],
        oauth_verifier
    )

    # Imprimir el token de acceso y su secreto
    print("""
    ¡Listo! Ahora puedes guardar estas credenciales en tu archivo .env:
    """)
    print(f'TUMBLR_ACCESS_TOKEN = "{access_token["oauth_token"]}"')
    print(f'TUMBLR_ACCESS_SECRET = "{access_token["oauth_token_secret"]}"')

    print("""
    Guarda estas líneas en tu archivo .env para usar el bot de publicación.
    """)

