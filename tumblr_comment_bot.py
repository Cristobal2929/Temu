import pytumblr
import os
from dotenv import load_dotenv
import time
import random

# Carga las variables de tu archivo .env
load_dotenv()

# Credenciales de Tumblr desde el archivo .env
TUMBLR_CONSUMER_KEY = os.getenv("TUMBLR_CONSUMER_KEY")
TUMBLR_CONSUMER_SECRET = os.getenv("TUMBLR_CONSUMER_SECRET")
TUMBLR_ACCESS_TOKEN = os.getenv("TUMBLR_ACCESS_TOKEN")
TUMBLR_ACCESS_SECRET = os.getenv("TUMBLR_ACCESS_SECRET")
LANDING_URL = os.getenv("LANDING_URL")

# Crea el cliente de Tumblr
client = pytumblr.TumblrRestClient(
    TUMBLR_CONSUMER_KEY,
    TUMBLR_CONSUMER_SECRET,
    TUMBLR_ACCESS_TOKEN,
    TUMBLR_ACCESS_SECRET
)

def find_and_comment():
    """Busca posts y deja un comentario con el enlace de la landing page."""
    
    # Palabras clave para buscar posts de ofertas y cupones
    tags = ['ofertas', 'descuentos', 'chollos', 'cupones']
    
    # Elige una palabra clave al azar
    chosen_tag = random.choice(tags)

    print(f"Buscando posts con la etiqueta: {chosen_tag}")
    
    # Busca posts públicos con la etiqueta elegida
    try:
        results = client.tagged(chosen_tag)
        
        if results:
            # Selecciona un post al azar de los resultados
            chosen_post = random.choice(results)
            post_id = chosen_post['id']
            blog_name = chosen_post['blog_name']
            
            # El mensaje de comentario
            comment_message = f"¡Wow! ¡No te pierdas estas ofertas! Consigue un cupón de 500€ aquí: {LANDING_URL}"
            
            # Rebloguea el post con el comentario. Esto crea una 'nota' que es el comentario
            client.reblog(
                blogname=blog_name,
                id=post_id,
                reblog_key=chosen_post['reblog_key'],
                comment=comment_message
            )
            print(f"Comentario exitoso en el post {post_id} del blog {blog_name}")
            
        else:
            print("No se encontraron posts para comentar.")

    except Exception as e:
        print(f"Error al intentar comentar: {e}")

if __name__ == "__main__":
    print("Bot de comentarios de Tumblr en funcionamiento...")
    while True:
        find_and_comment()
        
        # Espera 30 minutos (1800 segundos) para la próxima ejecución
        print(f"Tarea finalizada. Esperando 30 minutos para la próxima.")
        time.sleep(1800)

