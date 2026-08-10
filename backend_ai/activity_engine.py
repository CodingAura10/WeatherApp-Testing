def analyse_weather(temp, feels, humidity, wind, activity):

    score = 100

    factors = []
    reasons = []
    advice = []


    # ==========================================
    # RUNNING
    # ==========================================

    if activity == "🏃 Running":

        if temp >= 40:
            score -= 35
            factors.append(("🌡 Extreme Heat", -35))
            reasons.append("Extreme temperatures rapidly increase body heat during running.")

        elif temp >= 35:
            score -= 25
            factors.append(("🌡 High Temperature", -25))
            reasons.append("Running becomes significantly harder above 35°C.")

        elif temp >= 30:
            score -= 12
            factors.append(("🌡 Warm Temperature", -12))
            reasons.append("Warm weather gradually reduces endurance.")


        if feels >= 45:
            score -= 20
            factors.append(("🔥 Feels Like", -20))
            reasons.append("The body experiences much greater heat stress.")

        elif feels >= 40:
            score -= 15
            factors.append(("🔥 Feels Like", -15))
            reasons.append("Perceived heat is noticeably higher than the air temperature.")


        if humidity >= 80:
            score -= 20
            factors.append(("💧 Very Humid", -20))
            reasons.append("Sweat evaporates poorly, making cooling difficult.")

        elif humidity >= 65:
            score -= 12
            factors.append(("💧 Humid", -12))
            reasons.append("Humidity slows natural body cooling.")

        elif humidity >= 50:
            score -= 5
            factors.append(("💧 Slightly Humid", -5))


        if wind >= 25:
            score += 10
            factors.append(("💨 Strong Cooling Wind", +10))

        elif wind >= 15:
            score += 5
            factors.append(("💨 Cooling Breeze", +5))

        elif wind <= 4:
            score -= 5
            factors.append(("🥵 Stagnant Air", -5))


        advice.append("Run during early morning or after sunset.")
        advice.append("Carry water for runs longer than 30 minutes.")



    # ==========================================
    # CYCLING
    # ==========================================

    elif activity == "🚴 Cycling":

        if temp >= 40:
            score -= 30
            factors.append(("🌡 Extreme Heat", -30))
            reasons.append("Heat builds up during long rides.")

        elif temp >= 35:
            score -= 18
            factors.append(("🌡 High Temperature", -18))

        elif temp >= 30:
            score -= 8
            factors.append(("🌡 Warm Temperature", -8))


        if wind >= 35:
            score -= 20
            factors.append(("💨 Strong Headwind", -20))
            reasons.append("Strong winds make cycling physically demanding.")

        elif wind >= 25:
            score -= 10
            factors.append(("💨 Wind Resistance", -10))

        elif wind >= 12:
            score += 5
            factors.append(("💨 Pleasant Breeze", +5))


        if humidity >= 70:
            score -= 10
            factors.append(("💧 Humidity", -10))


        advice.append("Stay hydrated on rides longer than 45 minutes.")
        advice.append("Moderate wind provides comfortable airflow.")



    # ==========================================
    # WALKING
    # ==========================================

    elif activity == "🚶 Walking":

        if temp >= 40:
            score -= 25
            factors.append(("🌡 Extreme Heat", -25))

        elif temp >= 35:
            score -= 15
            factors.append(("🌡 High Temperature", -15))

        elif temp >= 30:
            score -= 5
            factors.append(("🌡 Warm Temperature", -5))


        if humidity >= 75:
            score -= 10
            factors.append(("💧 High Humidity", -10))


        advice.append("Walking is generally comfortable outside peak afternoon hours.")
        advice.append("Choose shaded routes whenever possible.")



    # ==========================================
    # OUTDOOR ACTIVITY
    # ==========================================

    elif activity == "🏖 Outdoor Activity":

        if temp >= 40:
            score -= 35
            factors.append(("🌡 Extreme Heat", -35))

        elif temp >= 35:
            score -= 25
            factors.append(("🌡 High Temperature", -25))

        elif temp >= 30:
            score -= 10
            factors.append(("🌡 Warm Temperature", -10))


        if humidity >= 70:
            score -= 10
            factors.append(("💧 Humidity", -10))


        advice.append("Schedule breaks in shaded areas.")
        advice.append("Limit long exposure during the afternoon.")



    # ==========================================
    # TRAVEL
    # ==========================================

    elif activity == "✈️ Travel":

        if temp >= 40:
            score -= 20
            factors.append(("🌡 Extreme Heat", -20))

        elif temp >= 35:
            score -= 10
            factors.append(("🌡 Warm Conditions", -10))


        if wind >= 30:
            score -= 10
            factors.append(("💨 Wind", -10))


        advice.append("Keep water available while travelling.")
        advice.append("Outdoor sightseeing is more comfortable during cooler hours.")



    # ==========================================
    # FINAL SCORE
    # ==========================================

    score = max(0, min(100, score))



    # ==========================================
    # WEATHER PERSONALITY
    # ==========================================

    if feels >= 42:

        personality = (
            "🔥 Intense Heat",
            "Conditions are physically demanding with significant heat stress."
        )

    elif humidity >= 75:

        personality = (
            "🌫 Heavy Humidity",
            "Moist air reduces the body's ability to cool itself."
        )

    elif wind >= 20:

        personality = (
            "🌬 Cooling Breeze",
            "Comfort is improved by stronger winds."
        )

    elif temp <= 18:

        personality = (
            "❄ Refreshingly Cool",
            "Cool weather makes outdoor activity comfortable."
        )

    else:

        personality = (
            "🌤 Balanced Weather",
            "Conditions are relatively stable."
        )


    return score, factors, reasons, advice, personality