# ==============================
# TREND ENGINE
# WeatherSense Future Decision Intelligence
# ==============================


from backend_ai.forecast_engine import (
    rank_activity_times
)



# ==============================
# COMPARE NOW VS FORECAST
# ==============================


def compare_now_vs_forecast(
    weather,
    forecast,
    activity
):


    current = {

        "temperature":
        weather["temperature"],

        "feels_like":
        weather["feels_like"],

        "humidity":
        weather["humidity"],

        "wind":
        weather["wind"]

    }



    future = []


    for item in forecast:

        future.append({

            "time":
            item["time"],

            "temperature":
            item["temperature"],

            "feels_like":
            item["feels_like"],

            "humidity":
            item["humidity"],

            "wind":
            item["wind"]

        })



    return {

        "current": current,

        "forecast": future,

        "activity": activity

    }





# ==============================
# FIND BEST WAIT TIME
# ==============================


def find_best_wait_time(
    forecast,
    activity
):


    results = rank_activity_times(

        forecast,

        activity

    )


    if not results:

        return None



    best = max(

        results,

        key=lambda x:x["score"]

    )


    return best





# ==============================
# COMFORT CHANGE
# ==============================


def calculate_comfort_change(
    now_score,
    future_score
):


    difference = future_score - now_score



    if difference >= 20:

        message = (
            f"Conditions improve significantly "
            f"by {difference} points."
        )


    elif difference >= 10:

        message = (
            f"Waiting improves conditions "
            f"by {difference} points."
        )


    elif difference > 0:

        message = (
            f"Small improvement of "
            f"{difference} points."
        )


    elif difference == 0:

        message = (
            "Conditions remain almost unchanged."
        )


    else:

        message = (
            f"Conditions become worse "
            f"by {abs(difference)} points."
        )



    return {

        "change": difference,

        "message": message

    }





# ==============================
# WAIT RECOMMENDATION
# ==============================


def generate_wait_recommendation(
    now_score,
    best_future
):


    if best_future is None:

        return (
            "No suitable future weather window found."
        )



    change = best_future["score"] - now_score



    if change >= 15:

        return (
            f"WeatherSense recommends waiting until "
            f"{best_future['time']} because conditions "
            f"improve by {change} points."
        )


    elif change > 0:

        return (
            f"A slightly better window appears at "
            f"{best_future['time']}."
        )


    else:

        return (
            "Current conditions are already close "
            "to the best available window."
        )
        