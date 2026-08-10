
# ==============================
# WEATHER API ENGINE
# WeatherSense Data Collection Layer
# ==============================

import requests

from config import API_KEY, UNITS


# ==============================
# CURRENT WEATHER
# ==============================

def get_current_weather(city):

    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}"
        f"&appid={API_KEY}"
        f"&units={UNITS}"
    )

    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException:
        return None

    if response.status_code != 200:
        return None

    data = response.json()

    rain = 0

    if "rain" in data:
        rain = data["rain"].get("1h", 0)

    return {
        "city": city,
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "wind": data["wind"]["speed"] * 3.6,
        "condition": data["weather"][0]["main"],
        "description": data["weather"][0]["description"],
        "clouds": data["clouds"]["all"],
        "visibility": data.get("visibility", 10000) / 1000,
        "rain": rain
    }


# ==============================
# COORDINATES
# ==============================

def get_coordinates(city):

    url = (
        "https://api.openweathermap.org/geo/1.0/direct"
        f"?q={city}"
        "&limit=1"
        f"&appid={API_KEY}"
    )

    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException:
        return None

    if response.status_code != 200:
        return None

    data = response.json()

    if not data:
        return None

    return {
        "lat": data[0]["lat"],
        "lon": data[0]["lon"]
    }


# ==============================
# AIR QUALITY INTELLIGENCE
# ==============================

def get_air_quality(city):

    coordinates = get_coordinates(city)

    if coordinates is None:
        return None

    lat = coordinates["lat"]
    lon = coordinates["lon"]

    url = (
        "https://api.openweathermap.org/data/2.5/air_pollution"
        f"?lat={lat}"
        f"&lon={lon}"
        f"&appid={API_KEY}"
    )

    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException:
        return None

    if response.status_code != 200:
        return None

    data = response.json()

    if not data.get("list"):
        return None

    pollution = data["list"][0]
    components = pollution["components"]

    pm25 = components["pm2_5"]
    pm10 = components["pm10"]

    if pm25 <= 12:
        air_level = "Good"
        health_score = 90

    elif pm25 <= 35.4:
        air_level = "Moderate"
        health_score = 70

    elif pm25 <= 55.4:
        air_level = "Unhealthy for Sensitive Groups"
        health_score = 45

    elif pm25 <= 150.4:
        air_level = "Unhealthy"
        health_score = 25

    else:
        air_level = "Very Unhealthy"
        health_score = 10

    return {
        "aqi": pollution["main"]["aqi"],
        "pm25": pm25,
        "pm10": pm10,
        "co": components["co"],
        "no2": components["no2"],
        "so2": components["so2"],
        "o3": components["o3"],
        "air_level": air_level,
        "health_score": health_score
    }


# ==============================
# HOURLY FORECAST
# ==============================

def get_hourly_forecast(city):

    url = (
        "https://api.openweathermap.org/data/2.5/forecast"
        f"?q={city}"
        f"&appid={API_KEY}"
        f"&units={UNITS}"
    )

    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException:
        return None

    if response.status_code != 200:
        return None

    data = response.json()

    forecast = []

    for item in data.get("list", []):

        rain = 0

        if "rain" in item:
            rain = item["rain"].get("3h", 0)

        forecast.append({
            "time": item["dt_txt"],
            "temperature": item["main"]["temp"],
            "feels_like": item["main"]["feels_like"],
            "humidity": item["main"]["humidity"],
            "pressure": item["main"]["pressure"],
            "wind": item["wind"]["speed"] * 3.6,
            "condition": item["weather"][0]["main"],
            "description": item["weather"][0]["description"],
            "clouds": item["clouds"]["all"],
            "rain": rain
        })

    return forecast

