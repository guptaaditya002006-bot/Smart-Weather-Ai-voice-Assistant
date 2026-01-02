import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")

BASE_WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
BASE_AIR_URL = "https://api.openweathermap.org/data/2.5/air_pollution"

if not API_KEY:
    raise ValueError("API Key not found. Please check your .env file")

