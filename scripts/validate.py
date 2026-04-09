def validate_data(data):
    current = data.get("current") 
    if not current:
        raise ValueError("Missing weather data")

    if current.get("temperature_2m") is None:
        raise ValueError("Temperature missing")

    if not isinstance(current.get("temperature_2m"), (int, float)):
        raise ValueError("Invalid temperature type")

    return True