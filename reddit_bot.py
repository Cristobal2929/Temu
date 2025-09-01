import praw
import os
from dotenv import load_dotenv
import random
import time

# Carga las variables de tu archivo .env
load_dotenv()

# Configuración de Reddit API
reddit = praw.Reddit(
    client_id=os.getenv("REDDIT_CLIENT_ID"),
    client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
    password=os.getenv("REDDIT_PASSWORD"),
    user_agent="mi_bot_de_marketing by u/nombre_de_usuario",
    username=os.getenv("REDDIT_USERNAME")
)

# Enlace a tu landing page
LANDING_URL = os.getenv("LANDING_URL")

# Subreddits de destino
# Esta es la lista que has encontrado y que sabes que funciona.
SUBREDDITS = ["TemuThings", "ofertas", "espanol"]

# Palabras clave para buscar en los posts
KEYWORDS = ["temu", "cupones", "descuento", "ofertas", "gratis", "codigo", "promo", "ahorro"]

# Variaciones de comentarios para evitar ser detectado como spam
# ¡Hemos quitado el enlace!
comments = [
    f"""
    ¡Hola! Si buscas cupones gratis para Temu, revisa mi perfil para encontrar el enlace.
    """,
    f"""
    ¡Acabo de encontrar un truco para conseguir vales de compra en Temu! Si te interesa, puedes encontrar el enlace en mi perfil.
    """,
    f"""
    Si estás buscando formas de ahorrar en Temu, hay una promoción activa para conseguir cupones gratis. Puedes encontrar más información en mi perfil.
    """
]

def comment_on_posts():
    if not reddit.read_only:
        for subreddit_name in SUBREDDITS:
            try:
                subreddit = reddit.subreddit(subreddit_name)
                for submission in subreddit.search(query=' OR '.join(KEYWORDS), sort='new', time_filter='day'):
                    if submission.num_comments < 10 and (time.time() - submission.created_utc < 86400):
                        comment_to_post = random.choice(comments)
                        submission.reply(comment_to_post)
                        print(f"Comentado en el post '{submission.title}' en r/{subreddit_name}")
                        print("El bot esperará 15 minutos para evitar el límite de Reddit.")
                        time.sleep(900)  # Espera 15 minutos
            except Exception as e:
                print(f"Error al buscar o comentar en r/{subreddit_name}: {e}")
    else:
        print("Error: Las credenciales de Reddit no son válidas o el bot no pudo iniciar sesión.")

if __name__ == "__main__":
    comment_on_posts()

