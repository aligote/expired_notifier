# config.py
import os
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_DATABASE"),
    "host": os.getenv("DB_HOST"),
    "port": int(os.getenv("DB_PORT", 5432)),
}

BOT_TOKEN = os.getenv("BOT_TOKEN", "")
WG_EASY_URL = os.getenv("WG_EASY_URL", "")
WG_EASY_PASSWORD = os.getenv("WG_EASY_PASSWORD", "")
