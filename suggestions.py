def get_suggestions(w):
    suggestions = []

    temp = w["temp_c"]
    condition = w["condition"].lower()
    wind = w["wind_kmh"]
    rain = w.get("rain", 0)

    # ☔ Rain related
    if "rain" in condition or rain > 0:
        suggestions.append("☔ Carry an umbrella")

    # 🔥 Heat warning
    if temp >= 38:
        suggestions.append("🔥 Heat alert! Stay hydrated and avoid direct sun")

    # 🧥 Cold warning
    if temp <= 10:
        suggestions.append("🧥 Cold weather – wear warm clothes")

    # 🌬 Wind warning
    if wind >= 30:
        suggestions.append("🌬 Strong winds – avoid open areas & biking")

    # 🌫 Fog / mist
    if "fog" in condition or "mist" in condition or "haze" in condition:
        suggestions.append("🚗 Low visibility – drive carefully")

    # ☀ Pleasant weather
    if not suggestions:
        suggestions.append("✅ Weather looks pleasant today")

    return suggestions
