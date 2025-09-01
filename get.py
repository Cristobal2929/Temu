import pytumblr
from requests_oauthlib import OAuth1Session

# Claves de tu aplicación (las que ya tienes)
consumer_key = "PDbLoYPEKaQqqZhjsX7vMcH6od3oKkNka33PcX77Dp2pcfG4lA"
consumer_secret = "2P3pCSbsddn1WKARrqH7TjIiUcl32F5pyGClRl7Zvjzx7LLvMR"

# URLs de OAuth de Tumblr
request_token_url = "https://www.tumblr.com/oauth/request_token"
authorize_url = "https://www.tumblr.com/oauth/authorize"
access_token_url = "https://www.tumblr.com/oauth/access_token"

# Paso 1: obtener request token
oauth = OAuth1Session(consumer_key, client_secret=consumer_secret)
fetch_response = oauth.fetch_request_token(request_token_url)

resource_owner_key = fetch_response.get("oauth_token")
resource_owner_secret = fetch_response.get("oauth_token_secret")

print("Request Token:", resource_owner_key)
print("Request Secret:", resource_owner_secret)

# Paso 2: redirigir al usuario a autorizar
print("Visita esta URL en tu navegador y autoriza la app:")
print(f"{authorize_url}?oauth_token={resource_owner_key}")

verifier = input("Introduce el PIN que aparece después de autorizar: ")

# Paso 3: intercambiar por access token
oauth = OAuth1Session(
    consumer_key,
    client_secret=consumer_secret,
    resource_owner_key=resource_owner_key,
    resource_owner_secret=resource_owner_secret,
    verifier=verifier,
)
oauth_tokens = oauth.fetch_access_token(access_token_url)

access_token = oauth_tokens["oauth_token"]
access_token_secret = oauth_tokens["oauth_token_secret"]

print("✅ OAUTH_TOKEN:", access_token)
print("✅ OAUTH_SECRET:", access_token_secret)
