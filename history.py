import json
from datetime import date

def save_history(city, data):
    record = {
        "date": str(date.today()),
        "temp": data["temp"],
        "condition": data["condition"]
    }

    try:
        with open("history.json", "r") as f:
            history = json.load(f)
    except:
        history = {}

    history.setdefault(city, []).append(record)

    with open("history.json", "w") as f:
        json.dump(history, f, indent=2)
