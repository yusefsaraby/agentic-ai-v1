def get_weather(city: str):
    if city.lower() == "san francisco":
        return "sunny"
    elif city.lower() == "seattle":
        return "rainy"
    elif city.lower() == "dallas":
        return "sunny"
    elif city.lower() == "plano":
        return "rainy"
    else:
        return "unknown"