import pytumblr
import os
from dotenv import load_dotenv
import random
import time

# Carga las variables de tu archivo .env
load_dotenv()

# Credenciales y nombre del blog desde el archivo .env
TUMBLR_CONSUMER_KEY = os.getenv("TUMBLR_CONSUMER_KEY")
TUMBLR_CONSUMER_SECRET = os.getenv("TUMBLR_CONSUMER_SECRET")
TUMBLR_ACCESS_TOKEN = os.getenv("TUMBLR_ACCESS_TOKEN")
TUMBLR_ACCESS_SECRET = os.getenv("TUMBLR_ACCESS_SECRET")
TUMBLR_BLOG_NAME = os.getenv("TUMBLR_BLOG_NAME")
LANDING_URL = os.getenv("LANDING_URL")

# --- Configuración de los posts ---
# Variaciones de los mensajes a publicar
post_captions = [
    f"¡Acabo de encontrar un truco para conseguir 500€ en TEMU! El enlace está aquí para que lo aproveches.\n{LANDING_URL}",
    f"¡Atención, cazadores de chollos! Consigue cupones gratis para tus compras en TEMU. Descubre cómo en este enlace.\n{LANDING_URL}",
    f"¿Buscas descuentos para TEMU? ¡Aquí tienes la mejor oferta! No te lo pierdas y haz clic aquí.\n{LANDING_URL}",
    f"¡Gana un regalo sorpresa! Sigue este enlace para conseguir cupones en Temu.\n{LANDING_URL}"
]

# Etiquetas para las publicaciones (¡muy importantes para el alcance!)
tags = ["ofertas", "temu", "chollos", "descuentos", "cupones", "promociones", "shopping", "gratis"]

def create_tumblr_client():
    """Crea y retorna un cliente de la API de Tumblr autenticado."""
    try:
        client = pytumblr.TumblrRestClient(
            TUMBLR_CONSUMER_KEY,
            TUMBLR_CONSUMER_SECRET,
            TUMBLR_ACCESS_TOKEN,
            TUMBLR_ACCESS_SECRET
        )
        client.info()
        return client
    except Exception as e:
        print(f"Error al crear el cliente de Tumblr. Asegúrate de que las credenciales en tu archivo .env sean correctas y que tienes conexión a Internet: {e}")
        return None

def create_text_post(client):
    """Crea una publicación de texto con un mensaje aleatorio y etiquetas."""
    if not client:
        print("No se pudo crear el cliente de Tumblr. No se publicará el post.")
        return

    post_body = random.choice(post_captions)
    try:
        response = client.create_text(
            TUMBLR_BLOG_NAME,
            state="published",
            title="¡OFERTA TEMU!",
            body=post_body,
            tags=tags
        )
        print("¡Publicación de texto creada con éxito!")
        print(f"Respuesta de la API: {response}")
    except Exception as e:
        print(f"Error al publicar en Tumblr: {e}")

def reblog_post(client):
    """Busca posts con etiquetas relevantes y rebloguea uno al azar."""
    if not client:
        print("No se pudo crear el cliente de Tumblr. No se reblogueará el post.")
        return

    # Etiquetas para buscar posts de otros
    search_tags = ["chollos", "ofertas", "cupones", "promociones"]
    
    # El comentario que se añadirá al reblog
    reblog_comment = f"¡Gran oferta! ¡Consigue el tuyo aquí! {LANDING_URL}"

    try:
        results = client.tagged(random.choice(search_tags))
        
        if results:
            post_to_reblog = random.choice(results)
            reblog_id = post_to_reblog['id']
            reblog_key = post_to_reblog['reblog_key']
            
            client.reblog(
                TUMBLR_BLOG_NAME,
                id=reblog_id,
                reblog_key=reblog_key,
                comment=reblog_comment
            )
            print("¡Post reblogueado con éxito!")
        else:
            print("No se encontraron posts para rebloguear.")

    except Exception as e:
        print(f"Error al rebloguear un post: {e}")

if __name__ == "__main__":
    tumblr_client = create_tumblr_client()
    if tumblr_client:
        print("Bot en funcionamiento 24/7...")

        while True:
            # Decide si publicar o rebloguear para simular actividad natural
            action = random.choice(["post", "reblog"])
            
            if action == "post":
                create_text_post(tumblr_client)
            else:
                reblog_post(tumblr_client)
                
            # Espera 2 horas antes de la próxima publicación
            # 2 horas = 2 * 60 minutos * 60 segundos = 7200 segundos
            wait_time = 7200
            print(f"Tarea finalizada. Esperando {wait_time} segundos para la próxima.")
            time.sleep(wait_time)

