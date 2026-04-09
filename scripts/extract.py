import requests

def extract_data():
    url = "https://api.open-meteo.com/v1/forecast?latitude=13.08&longitude=80.27&current=temperature_2m,relative_humidity_2m,wind_speed_10m&timezone=Asia/Kolkata"
    response = requests.get(url, timeout=5)
    if response.status_code != 200:
        raise Exception("API request failed")

    return response.json()