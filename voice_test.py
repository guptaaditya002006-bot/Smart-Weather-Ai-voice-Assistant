import pyttsx3

engine = pyttsx3.init(driverName="sapi5")
engine.say("Hello Aditya, your voice engine is working.")
engine.runAndWait()
