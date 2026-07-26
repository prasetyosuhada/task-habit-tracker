from app.env import get_env, get_int_env

DATABASE_URL = get_env("DATABASE_URL")
BACKEND_PORT = get_int_env("BACKEND_PORT", 8000)
