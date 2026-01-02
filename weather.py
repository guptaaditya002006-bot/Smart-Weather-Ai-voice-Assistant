import requests
#
from units import c_to_f, ms_to_kmh, hpa_to_atm
from datetime import datetime
from config import API_KEY, BASE_WEATHER_URL, BASE_AIR_URL

def fetch_weather(city):
    response = requests.get(
        BASE_WEATHER_URL,
        params={
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }
    )
    if response.status_code != 200:
        return None
    return response.json()

def fetch_air(lat, lon):
    response = requests.get(
        BASE_AIR_URL,
        params={
            "lat": lat,
            "lon": lon,
            "appid": API_KEY
        }
    )
    return response.json()
#
def fetch_forecast(city):
    response = requests.get(
        "https://api.openweathermap.org/data/2.5/forecast",
        params={
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }
    )
    if response.status_code != 200:
        return None
    return response.json()

def format_weather(data, air):
    temp_c = data["main"]["temp"]
    feels_c = data["main"]["feels_like"]
    wind_ms = data["wind"]["speed"]
    pressure_hpa = data["main"]["pressure"]

    return {
        # Temperature
        "temp_c": temp_c,
        "temp_f": c_to_f(temp_c),
        "feels_c": feels_c,
        "feels_f": c_to_f(feels_c),

        # Wind
        "wind_ms": wind_ms,
        "wind_kmh": ms_to_kmh(wind_ms),

        # Pressure
        "pressure_hpa": pressure_hpa,
        "pressure_atm": hpa_to_atm(pressure_hpa),

        # Other data
        "humidity": data["main"]["humidity"],
        "condition": data["weather"][0]["description"],
        "rain": data.get("rain", {}).get("1h", 0),
        "sunrise": datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%H:%M"),
        "sunset": datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%H:%M"),
        "aqi": air["list"][0]["main"]["aqi"] if air else "N/A"
    }

def fetch_forecast(city):
    response = requests.get(
        "https://api.openweathermap.org/data/2.5/forecast",
        params={
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }
    )
    if response.status_code != 200:
        return None
    return response.json()

