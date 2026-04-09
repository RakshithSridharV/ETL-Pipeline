from config import DB_CONFIG
import psycopg2

def get_connection():
    conn = psycopg2.connect(**DB_CONFIG)
    return conn


if __name__ == "__main__":
    try:
        conn = get_connection()
        print("✅ Connected to PostgreSQL successfully!")
        conn.close()
    except Exception as e:
        print("❌ Connection failed:", e)