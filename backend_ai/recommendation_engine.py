# ==============================
# WEATHER SENSE RECOMMENDATION ENGINE
# Personalised Action Suggestions
# ==============================


def generate_recommendations(
    score,
    temp,
    feels,
    humidity,
    wind,
    activity,
    condition="Clear",
    air_quality=None,
    health_risks=None,
    best_time=None
):


    recommendations = []



    # ==========================
    # SCORE BASED
    # ==========================


    if score >= 85:

        recommendations.append(
            "Current conditions are excellent for this activity."
        )


    elif score >= 70:

        recommendations.append(
            "Conditions are suitable with minor adjustments if needed."
        )


    elif score >= 50:

        recommendations.append(
            "Conditions are manageable. Adjust intensity and duration if needed."
        )


    else:

        recommendations.append(
            "Consider delaying this activity until conditions improve."
        )




    # ==========================
    # HEAT INTELLIGENCE
    # ==========================


    if feels >= 40:

        recommendations.append(
            "High heat stress expected. Prefer early morning or evening activity."
        )


    elif feels >= 35:

        recommendations.append(
            "Warm conditions detected. Take regular cooling breaks."
        )




    # ==========================
    # ACTIVITY SPECIFIC
    # ==========================


    if activity == "🏃 Running":


        if feels >= 35:

            recommendations.append(
                "Running generates additional body heat. Reduce distance or intensity."
            )


        else:

            recommendations.append(
                "Maintain normal running intensity under current conditions."
            )



    elif activity == "🚴 Cycling":


        recommendations.append(
            "Use shaded routes and maintain hydration during longer rides."
        )



    elif activity == "🚶 Walking":


        recommendations.append(
            "Walking is suitable, but avoid prolonged direct sunlight."
        )



    elif activity == "🏖 Outdoor Activity":


        recommendations.append(
            "Plan breaks and access to shade during outdoor activities."
        )



    elif activity == "✈️ Travel":


        recommendations.append(
            "Plan outdoor movement around the most comfortable weather period."
        )




    # ==========================
    # WIND
    # ==========================


    if wind >= 30:

        recommendations.append(
            "Strong winds may affect comfort and outdoor safety."
        )


    elif wind >= 15:

        recommendations.append(
            "Cooling airflow may improve comfort during outdoor activity."
        )


    else:

        recommendations.append(
            "Low wind may reduce natural cooling."
        )




    # ==========================
    # WEATHER CONDITIONS
    # ==========================


    if condition in [
        "Thunderstorm",
        "Storm"
    ]:

        recommendations.append(
            "Severe weather detected. Avoid outdoor activity."
        )


    elif condition in [
        "Rain",
        "Drizzle"
    ]:

        recommendations.append(
            "Wet conditions may affect outdoor comfort and safety."
        )




    # ==========================
    # AIR QUALITY
    # ==========================


    if air_quality:


        if air_quality["aqi"] >= 4:

            recommendations.append(
                "Poor air quality detected. Avoid intense outdoor activity, especially for sensitive individuals."
            )


        elif air_quality["aqi"] == 3:

            recommendations.append(
                "Moderate pollution detected. Consider shorter outdoor sessions."
            )




    # ==========================
    # HEALTH RISK CONNECTION
    # ==========================


    if health_risks:


        for risk in health_risks:


            if risk["level"] == "High":

                recommendations.append(

                    f"{risk['title']} risk is high. Take preventive measures."

                )



    # ==========================
    # WAIT TIME
    # ==========================


    if best_time:


        improvement = best_time["score"] - score


        if improvement > 10:

            recommendations.append(

                f"Waiting until {best_time['time']} may improve conditions by {improvement} points."

            )



    return recommendations