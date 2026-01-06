import requests
import os

def fetch_weather(city: str) -> dict:
    api_key = os.getenv("WEATHER_API_KEY")

    if not api_key:
        return {"error": "API key missing"}

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    r = requests.get(url, params=params)

    if r.status_code != 200:
        return {"error": f"Failed for {city}"}

    data = r.json()

    return {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "condition": data["weather"][0]["description"].title(),
        "wind_speed": data["wind"]["speed"]
    }
