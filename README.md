1. 🌦️ Weather Voice AI

Weather Voice AI is a Windows desktop application that provides real-time weather information for any city with both text display and voice output.The app fetches live data using the OpenWeather API and presents it in a clean, easy-to-use interface.

2. ✨ Features

🌍 Get real-time weather for any city
🔊 Speaks weather information aloud (Text-to-Speech)
🖥️ Displays weather details inside the app
🌦️ Weather icons (sun, clouds, rain, etc.)
🌡️ Temperature & “feels like” data
💧 Humidity, pressure & wind speed
🌅 Sunrise & sunset timings
🫁 Air Quality Index (AQI)
🚫 Handles no-internet & city-not-found errors
📦 Works as a standalone Windows .exe file

3. 🖥️ System Requirements

Windows 10 / 11
Internet connection (required to fetch weather)
Microphone not required
No Python installation needed to run the EXE

4. 🚀 How to Use (For Users)

Open the application
👉 Double-click WeatherVoiceAI.exe

Enter the city name
Example : Delhi
Click Get Weather
The app will : Show weather details on screen

Speak the weather information aloud 🔊

📄 Weather Information Provided

Weather condition (cloudy, rainy, clear, etc.)

Current temperature

Feels-like temperature

Humidity

Atmospheric pressure

Wind speed

Sunrise & sunset time

Air Quality Index (AQI)

⚠️ Common Messages Explained

“No internet connection.”
→ Please check your internet and try again.

“City not found.”
→ The city name may be incorrect. Try another city.

🛠️ Built With (For Developers)

Python

Tkinter (GUI)

OpenWeather API

pyttsx3 (Text-to-Speech)

Requests

PyInstaller (EXE creation)

📦 Project Structure (Source Code)
WeatherVoiceAI/
│
├── gui.py
├── main.py
├── weather.py
├── voice.py
├── utils.py
├── config.py
├── requirements.txt
├── .env
└── dist/
    └── WeatherVoiceAI.exe

🔐 API Key Note

This application uses the OpenWeather API.
The API key is stored securely using environment variables and is not hard-coded.

🏆 Use Cases

Daily weather updates

Assistive voice-based weather access

Beginner-to-intermediate Python project

Hackathon / college project

Desktop software demonstration

👨‍💻 Author

Aditya Gupta
Weather Voice AI – Python Desktop Application

📌 Future Improvements (Planned)

🎤 Voice input (speech-to-text)

🔔 Daily weather notifications

🎨 Custom themes & icons

🌍 Auto-detect user location