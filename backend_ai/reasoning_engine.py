def generate_ai_insight(
    activity,
    weather,
    forecast
):

    temp = weather["temperature"]
    feels = weather["feels_like"]
    humidity = weather["humidity"]
    wind = weather["wind"]
    clouds = weather.get("clouds", 0)

    parts = []

    # ==========================
    # Temperature
    # ==========================

    if temp >= 40:
        parts.append(
            f"Extreme heat ({temp:.1f}°C) is likely to reduce comfort and increase physical strain."
        )

    elif temp >= 35:
        parts.append(
            f"Warm temperatures ({temp:.1f}°C) are manageable but prolonged outdoor activity may become tiring."
        )

    elif temp >= 22:
        parts.append(
            f"Comfortable temperature ({temp:.1f}°C) supports most outdoor activities."
        )

    else:
        parts.append(
            f"Cool weather ({temp:.1f}°C) should feel comfortable for extended outdoor activity."
        )

    # ==========================
    # Feels Like
    # ==========================

    difference = feels - temp

    if difference >= 5:
        parts.append(
            "The high feels-like temperature suggests your body will experience considerably more heat than the thermometer indicates."
        )

    elif difference >= 2:
        parts.append(
            "Humidity is making conditions feel slightly warmer than the actual air temperature."
        )

    # ==========================
    # Humidity
    # ==========================

    if humidity >= 80:
        parts.append(
            "Very high humidity will reduce sweat evaporation, making cooling much less effective."
        )

    elif humidity >= 65:
        parts.append(
            "Humidity may slightly reduce natural body cooling."
        )

    elif humidity <= 30:
        parts.append(
            "Low humidity allows efficient cooling but may increase dehydration."
        )

    else:
        parts.append(
            "Humidity is within a comfortable range."
        )

    # ==========================
    # Wind
    # ==========================

    if wind >= 25:
        parts.append(
            "Strong winds provide cooling but may affect comfort during cycling or travel."
        )

    elif wind >= 15:
        parts.append(
            "A moderate breeze provides useful cooling."
        )

    elif wind <= 5:
        parts.append(
            "Very light wind means there is little natural cooling."
        )

    # ==========================
    # Cloud Cover
    # ==========================

    if clouds >= 80:
        parts.append(
            "Heavy cloud cover reduces direct sunlight and may improve outdoor comfort."
        )

    elif clouds >= 40:
        parts.append(
            "Partial cloud cover provides occasional shade."
        )

    # ==========================
    # Activity Advice
    # ==========================

    if activity == "🏃 Running":

        if feels >= 38:
            parts.append(
                "Running is possible but a cooler time of day would be significantly more comfortable."
            )
        else:
            parts.append(
                "Current conditions are generally suitable for running."
            )

    elif activity == "🚴 Cycling":

        if wind >= 20:
            parts.append(
                "The breeze improves cooling although stronger gusts may increase riding effort."
            )
        else:
            parts.append(
                "Cycling conditions appear comfortable."
            )

    elif activity == "🚶 Walking":

        parts.append(
            "Walking is one of the least weather-sensitive activities under current conditions."
        )

    elif activity == "🏖 Outdoor Activity":

        if temp >= 35:
            parts.append(
                "Consider limiting continuous sun exposure and taking regular breaks."
            )
        else:
            parts.append(
                "Outdoor recreation should remain comfortable."
            )

    elif activity == "✈️ Travel":

        parts.append(
            "Weather should have only a minor effect on general travel comfort."
        )

    # ==========================
    # Forecast Intelligence
    # ==========================

    if forecast:

        coolest = min(
            forecast,
            key=lambda x: x["temperature"]
        )

        if coolest["temperature"] <= temp - 5:
            parts.append(
                f"Temperatures are expected to cool later, reaching around {coolest['temperature']:.1f}°C."
            )

    return " ".join(parts)