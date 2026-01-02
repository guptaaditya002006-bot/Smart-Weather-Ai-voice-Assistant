def get_prediction(forecast):
    if not forecast or "list" not in forecast:
        return "⚠ Unable to predict weather right now"

    next_hours = forecast["list"][:4]  # next ~12 hours

    temps = []
    rain_expected = False
    strong_wind = False

    for item in next_hours:
        temps.append(item["main"]["temp"])

        if "rain" in item:
            rain_expected = True

        if item["wind"]["speed"] * 3.6 >= 30:  # km/h
            strong_wind = True

    prediction = []

    # 🌧 Rain
    if rain_expected:
        prediction.append("🌧 Rain likely in the next few hours")

    # 🌡 Temperature trend
    if temps[-1] > temps[0] + 2:
        prediction.append("📈 Temperature likely to rise")
    elif temps[-1] < temps[0] - 2:
        prediction.append("📉 Temperature likely to fall")
    else:
        prediction.append("➡ Temperature will remain stable")

    # 🌬 Wind
    if strong_wind:
        prediction.append("🌬 Strong winds expected")

    return " | ".join(prediction)
