def transform_data(raw_data):
    current = raw_data.get("current", {}) 
    temp = float(current["temperature_2m"])  
    wind = float(current["wind_speed_10m"]) 
    
    if not (-10 <= temp <= 55):
        raise ValueError(f"Temperature out of valid range: {temp}")

    return {
        "temperature": temp,
        "windspeed":   wind,
        "humidity":    int(current.get("relative_humidity_2m", 0)),
        "time":        current["time"],
    }

