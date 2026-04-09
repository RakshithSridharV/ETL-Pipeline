from dotenv import load_dotenv
import os
from pathlib import Path

# Get absolute path of project root
BASE_DIR = Path(__file__).resolve().parent

# Load .env explicitly
load_dotenv(dotenv_path=BASE_DIR / ".env")

DB_CONFIG = {
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
}