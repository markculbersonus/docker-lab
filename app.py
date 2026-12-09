
import os, socket
from flask import Flask
import redis

app = Flask(__name__)
r = redis.Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379, socket_connect_timeout=1)

@app.get("/")
def index():
    try:
        hits = r.incr("hits")
    except redis.exceptions.ConnectionError:
        hits = "redis unavailable"
    return {"env": os.getenv("APP_ENV", "dev"), "host": socket.gethostname(), "hits": hits}

@app.get("/health")
def health():
    return {"status": "ok"}
