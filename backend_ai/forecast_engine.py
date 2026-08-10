from datetime import datetime, timedelta


# ==========================================================
# BASE COMFORT MODEL
# ==========================================================

def calculate_forecast_comfort(
    temp,
    feels_like,
    humidity,
    wind,
    clouds=0,
    rain=0
):

    score = 100
    reasons = []

    if temp >= 42:
        score -= 40
        reasons.append("Extreme heat")

    elif temp >= 38:
        score -= 28
        reasons.append("Very hot")

    elif temp >= 34:
        score -= 18
        reasons.append("Hot")

    elif temp >= 30:
        score -= 8
        reasons.append("Warm")

    elif 18 <= temp <= 28:
        score += 3
        reasons.append("Comfortable temperature")

    elif temp <= 8:
        score -= 20
        reasons.append("Cold")

    if feels_like - temp >= 6:
        score -= 18
        reasons.append("Feels hotter than actual")

    elif feels_like - temp >= 3:
        score -= 8
        reasons.append("Heat perception")

    if humidity >= 85:
        score -= 20
        reasons.append("Very humid")

    elif humidity >= 70:
        score -= 12
        reasons.append("Humid")

    elif humidity >= 60:
        score -= 6
        reasons.append("Slight humidity")

    if 8 <= wind <= 20:
        score += 5
        reasons.append("Cooling breeze")

    elif wind >= 35:
        score -= 10
        reasons.append("Strong wind")

    if clouds >= 90:
        score -= 2

    elif clouds >= 60:
        score += 1

    if rain >= 5:
        score -= 25
        reasons.append("Heavy rain")

    elif rain > 0:
        score -= 10
        reasons.append("Rain")

    score = max(0, min(100, score))

    return score, reasons


# ==========================================================
# NEXT 24 HOURS
# ==========================================================

def analyse_forecast(forecast):

    analysed = []

    now = datetime.now()
    limit = now + timedelta(hours=24)

    for item in forecast:

        forecast_time = datetime.strptime(
            item["time"],
            "%Y-%m-%d %H:%M:%S"
        )

        if forecast_time > limit:
            continue

        score, reasons = calculate_forecast_comfort(
            item["temperature"],
            item["feels_like"],
            item["humidity"],
            item["wind"],
            item.get("clouds", 0),
            item.get("rain", 0)
        )

        analysed.append({
            "time": item["time"],
            "score": score,
            "temperature": item["temperature"],
            "reasons": reasons
        })

    return analysed


# ==========================================================
# BEST TIME
# ==========================================================

def find_best_time(analysed_forecast):

    if not analysed_forecast:
        return None

    return max(
        analysed_forecast,
        key=lambda x: x["score"]
    )


# ==========================================================
# ACTIVITY RANKING
# ==========================================================

def rank_activity_times(forecast, activity):

    results = []

    for item in forecast:

        score, reasons = calculate_forecast_comfort(
            item["temperature"],
            item["feels_like"],
            item["humidity"],
            item["wind"],
            item.get("clouds", 0),
            item.get("rain", 0)
        )

        temp = item["temperature"]
        feels = item["feels_like"]
        humidity = item["humidity"]
        wind = item["wind"]
        rain = item.get("rain", 0)

        # ---------------- Running ----------------

        if activity == "🏃 Running":

            if temp >= 35:
                score -= 20
                reasons.append("Running in heat")

            if feels >= 40:
                score -= 15
                reasons.append("High heat strain")

            if humidity >= 70:
                score -= 10
                reasons.append("Humidity slows cooling")

        # ---------------- Cycling ----------------

        elif activity == "🚴 Cycling":

            if 10 <= wind <= 20:
                score += 5
                reasons.append("Cooling airflow")

            elif wind >= 30:
                score -= 10
                reasons.append("Strong headwind")

        # ---------------- Walking ----------------

        elif activity == "🚶 Walking":

            if temp >= 38:
                score -= 12
                reasons.append("Hot walking conditions")

        # ---------------- Outdoor ----------------

        elif activity == "🏖 Outdoor Activity":

            if feels >= 40:
                score -= 18
                reasons.append("High heat exposure")

            if humidity >= 75:
                score -= 8

        # ---------------- Travel ----------------

        elif activity == "✈️ Travel":

            if temp >= 40:
                score -= 12

            if rain >= 5:
                score -= 10
                reasons.append("Rain may affect travel")

        score = max(0, min(100, score))

        results.append({
            "time": item["time"],
            "score": score,
            "temperature": temp,
            "reasons": reasons
        })

    return results