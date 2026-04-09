import json
from scripts.db import get_connection

def load_raw(data):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO weather_raw (raw_json) VALUES (%s)",
        (json.dumps(data),)
    )

    conn.commit()
    cur.close()
    conn.close()


def load_processed(data):
    conn = get_connection()
    cur = conn.cursor()


    cur.execute("""
    INSERT INTO weather_processed (temperature, windspeed, humidity, recorded_at)
    VALUES (%s, %s, %s, %s)
    ON CONFLICT (recorded_at) DO NOTHING""", 
    (data["temperature"], data["windspeed"], data["humidity"], data["time"]))

    conn.commit()
    cur.close()
    conn.close()


def log_pipeline(status, records, error=None):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO pipeline_logs (status, records_processed, error_message)
        VALUES (%s, %s, %s)
        """,
        (status, records, error)
    )

    conn.commit()
    cur.close()
    conn.close()