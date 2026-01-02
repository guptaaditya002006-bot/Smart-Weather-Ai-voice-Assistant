from voice import speak
from weather import fetch_weather, fetch_air, format_weather
from utils import is_internet_available
import threading
from suggestions import get_suggestions
from weather import fetch_forecast
from prediction import get_prediction


# ---------------- NON-BLOCKING SPEAK ---------------- #

_speak_thread = None

def speak_async(text):
    global _speak_thread

    def run():
        speak(text)

    _speak_thread = threading.Thread(target=run, daemon=True)
    _speak_thread.start()


# ---------------- MAIN GUI FUNCTION ---------------- #

def run_gui(city):
    # Internet check
    if not is_internet_available():
        msg = "No internet connection."
        # speak_async(msg)
        speak(msg)
        return msg

    # Fetch weather
    data = fetch_weather(city)
    if not data:
        msg = "City not found."
        # speak_async(msg)
        speak(msg)
        return msg

    # Fetch air quality
    air = fetch_air(data["coord"]["lat"], data["coord"]["lon"])
    w = format_weather(data, air)

    # Weather icon mapping
    icon_map = {
        "clear": "☀️",
        "clouds": "☁️",
        "rain": "🌧️",
        "drizzle": "🌦️",
        "thunderstorm": "⛈️",
        "snow": "❄️",
        "mist": "🌫️",
        "haze": "🌫️",
        "smoke": "🌫️",
        "fog": "🌫️"
    }

    condition_key = w["condition"].split()[0].lower()
    icon = icon_map.get(condition_key, "🌡️")

    # -------- BASE REPORT --------
    report = (
        f"{icon} Weather in {city}\n"
        f"Condition: {w['condition']}\n"
        f"Temperature: {w['temp_c']} °C / {w['temp_f']} °F "
        f"(feels like {w['feels_c']} °C)\n"
        f"Humidity: {w['humidity']}%\n"
        f"Pressure: {w['pressure_hpa']} hPa / {w['pressure_atm']} atm\n"
        f"Wind: {w['wind_ms']} m/s / {w['wind_kmh']} km/h\n"
        f"Sunrise: {w['sunrise']}   Sunset: {w['sunset']}\n"
        f"AQI: {w['aqi']}"
    )

    # -------- SMART SUGGESTIONS --------
    tips = get_suggestions(w)          # ALWAYS runs
    suggestion_text = "\n".join(tips)  # ALWAYS created
    report += "\n\n💡 Suggestions:\n" + suggestion_text

    # print("SUGGESTIONS:", suggestion_text)


    # -------- WEATHER PREDICTION --------
    forecast_data = fetch_forecast(city)
    prediction = get_prediction(forecast_data)
    report += "\n\n🔮 Prediction:\n" + prediction

    # Speak + return for GUI
    # speak(report)
    # return report
    # Speak + return for GUI
    speak_async(report)
    return report

  