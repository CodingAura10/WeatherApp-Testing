# ==============================
# WEATHER RISK ENGINE
# WeatherSense Environmental Intelligence
# ==============================



# ==============================
# ACTIVITY HEAT MULTIPLIER
# ==============================


def calculate_activity_heat_multiplier(
    activity
):

    multipliers = {

        "🏃 Running": 1.4,

        "🚴 Cycling": 1.2,

        "🏖 Outdoor Activity": 1.3,

        "🚶 Walking": 0.8,

        "✈️ Travel": 0.6

    }


    return multipliers.get(
        activity,
        1
    )





# ==============================
# HEAT STRESS
# ==============================


def calculate_heat_stress(
    temp,
    feels,
    humidity,
    activity
):

    risk_score = 0



    if temp >= 40:

        risk_score += 50


    elif temp >= 35:

        risk_score += 35


    elif temp >= 30:

        risk_score += 15





    if feels >= 45:

        risk_score += 40


    elif feels >= 40:

        risk_score += 25


    elif feels >= 35:

        risk_score += 10





    if humidity >= 75:

        risk_score += 20


    elif humidity >= 60:

        risk_score += 10





    multiplier = calculate_activity_heat_multiplier(
        activity
    )


    risk_score = round(
        min(100, risk_score * multiplier)
    )





    if risk_score >= 70:


        level = "High"


        message = (
            "Extreme heat may significantly increase fatigue, "
            "dehydration and heat strain."
        )



    elif risk_score >= 35:


        level = "Moderate"


        message = (
            "Warm conditions may cause discomfort during "
            "long outdoor exposure."
        )



    else:


        level = "Low"


        message = (
            "Heat conditions are unlikely to create major stress."
        )



    return {

        "level": level,

        "score": risk_score,

        "message": message

    }






# ==============================
# HYDRATION
# ==============================


def calculate_hydration_need(
    temp,
    feels,
    activity
):

    score = 0



    if temp >= 35:

        score += 40


    elif temp >= 30:

        score += 20





    if feels >= 40:

        score += 30





    if activity in [

        "🏃 Running",

        "🚴 Cycling"

    ]:

        score += 25



    elif activity == "🏖 Outdoor Activity":

        score += 15





    score = min(
        100,
        score
    )





    if score >= 60:


        level = "High"


        message = (
            "High fluid loss expected. "
            "Hydration breaks are recommended."
        )



    elif score >= 30:


        level = "Moderate"


        message = (
            "Moderate hydration needs expected."
        )



    else:


        level = "Low"


        message = (
            "Normal hydration should be sufficient."
        )



    return {

        "level": level,

        "score": score,

        "message": message

    }






# ==============================
# OUTDOOR EXPOSURE
# ==============================


def calculate_outdoor_risk(
    temp,
    humidity,
    wind,
    condition="Clear"
):

    risk = 0



    if temp >= 38:

        risk += 40


    elif temp >= 33:

        risk += 20





    if humidity >= 70:

        risk += 25





    if wind < 10:

        risk += 15





    if condition in [

        "Thunderstorm",

        "Storm"

    ]:

        risk += 40



    elif condition in [

        "Rain",

        "Drizzle"

    ]:

        risk += 20





    risk = min(
        100,
        risk
    )





    if risk >= 60:


        level = "High"


        message = (
            "Outdoor exposure should be limited. "
            "Consider safer conditions."
        )



    elif risk >= 30:


        level = "Moderate"


        message = (
            "Outdoor activity is possible but comfort may decrease."
        )



    else:


        level = "Low"


        message = (
            "Outdoor exposure risk is currently manageable."
        )



    return {

        "level": level,

        "score": risk,

        "message": message

    }






# ==============================
# WIND IMPACT
# ==============================


def calculate_wind_impact(
    wind,
    activity
):


    if wind >= 35:


        return {

            "level": "High",

            "score": 80,

            "message":
            "Strong winds may reduce comfort and affect safety."

        }





    if activity in [

        "🏃 Running",

        "🚴 Cycling"

    ]:


        if 15 <= wind < 30:


            return {

                "level": "Positive",

                "score": 20,

                "message":
                "Cooling airflow improves comfort during activity."

            }





    return {

        "level": "Low",

        "score": 10,

        "message":
        "Wind has limited impact on current conditions."

    }






# ==============================
# WEATHER HAZARD
# ==============================


def calculate_weather_hazard(
    condition
):


    hazards = {

        "Thunderstorm": 90,

        "Storm": 90,

        "Rain": 40,

        "Drizzle": 25,

        "Snow": 50,

        "Clear": 0,

        "Clouds": 5

    }



    score = hazards.get(
        condition,
        0
    )





    if score >= 70:


        level = "High"


        message = (
            "Severe weather conditions detected."
        )



    elif score >= 30:


        level = "Moderate"


        message = (
            "Weather conditions may affect outdoor plans."
        )



    else:


        level = "Low"


        message = (
            "No significant weather hazards detected."
        )



    return {

        "level": level,

        "score": score,

        "message": message

    }






# ==============================
# OVERALL ENVIRONMENTAL RISK
# ==============================


def calculate_environmental_risk(
    heat,
    hydration,
    outdoor,
    wind,
    hazard
):


    risk = (

        heat["score"] * 0.35 +

        hydration["score"] * 0.20 +

        outdoor["score"] * 0.25 +

        wind["score"] * 0.05 +

        hazard["score"] * 0.15

    )



    risk = round(
        min(
            100,
            risk
        )
    )





    if risk >= 70:


        level = "High"


        message = (
            "Environmental conditions may create significant discomfort or safety concerns."
        )



    elif risk >= 35:


        level = "Moderate"


        message = (
            "Conditions are manageable but require awareness."
        )



    else:


        level = "Low"


        message = (
            "Environmental conditions are generally favourable."
        )



    return {

        "level": level,

        "score": risk,

        "message": message

    }






# ==============================
# UV EXPOSURE
# ==============================


def calculate_uv_risk(
    uv_index
):


    if uv_index >= 8:


        return {

            "level": "High",

            "score": 80,

            "message":
            "Very high UV exposure. Sun protection is recommended."

        }



    elif uv_index >= 5:


        return {

            "level": "Moderate",

            "score": 50,

            "message":
            "Moderate UV exposure. Protection may be needed."

        }



    else:


        return {

            "level": "Low",

            "score": 15,

            "message":
            "UV exposure is currently manageable."

        }
        