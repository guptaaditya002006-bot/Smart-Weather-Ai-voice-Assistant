import pyttsx3

# Initialize TTS engine (Windows)

engine = pyttsx3.init(driverName="sapi5")
engine.setProperty("rate", 160)
engine.setProperty("volume", 1.0)

def speak(text: str):
    engine.say(text)
    engine.runAndWait()


