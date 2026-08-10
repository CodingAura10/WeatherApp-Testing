# ==============================
# WEATHER SENSE HEALTH ENGINE
# Environmental Health Intelligence
# ==============================


from backend_ai.risk_engine import (

    calculate_heat_stress,

    calculate_hydration_need,

    calculate_outdoor_risk,

    calculate_wind_impact,

    calculate_weather_hazard

)



def generate_health_risks(

    temp,

    feels,

    humidity,

    wind,

    activity,

    condition,

    air_quality=None

):


    risks = []



    # ==========================
    # HEAT STRESS
    # ==========================


    heat = calculate_heat_stress(

        temp,

        feels,

        humidity,

        activity

    )


    risks.append({

        "title": "🔥 Heat Stress",

        "level": heat["level"],

        "score": heat["score"],

        "message": heat["message"]

    })




    # ==========================
    # HYDRATION
    # ==========================


    hydration = calculate_hydration_need(

        temp,

        feels,

        activity

    )


    risks.append({

        "title": "💧 Hydration",

        "level": hydration["level"],

        "score": hydration["score"],

        "message": hydration["message"]

    })




    # ==========================
    # AIR QUALITY
    # ==========================


    if air_quality:


        if air_quality["aqi"] >= 4:


            risks.append({

                "title": "🫁 Air Quality",

                "level": "High",

                "score": 80,

                "message":
                "Poor air quality detected. Reduce prolonged outdoor exposure."

            })


        elif air_quality["aqi"] == 3:


            risks.append({

                "title": "🫁 Air Quality",

                "level": "Moderate",

                "score": 50,

                "message":
                "Moderate pollution levels may affect sensitive individuals."

            })


        else:


            risks.append({

                "title": "🫁 Air Quality",

                "level": "Low",

                "score": 10,

                "message":
                "Air quality is suitable for outdoor activity."

            })


    else:


        risks.append({

            "title": "🫁 Air Quality",

            "level": "Unavailable",

            "score": 0,

            "message":
            "Air quality data unavailable."

        })




    # ==========================
    # OUTDOOR EXPOSURE
    # ==========================


    outdoor = calculate_outdoor_risk(

        temp,

        humidity,

        wind,

        condition

    )


    risks.append({

        "title": "☀️ Outdoor Exposure",

        "level": outdoor["level"],

        "score": outdoor["score"],

        "message": outdoor["message"]

    })




    # ==========================
    # WIND
    # ==========================


    wind_result = calculate_wind_impact(

        wind,

        activity

    )


    risks.append({

        "title": "💨 Wind Impact",

        "level": wind_result["level"],

        "score": wind_result["score"],

        "message": wind_result["message"]

    })




    # ==========================
    # WEATHER HAZARD
    # ==========================


    hazard = calculate_weather_hazard(

    condition

    )


    risks.append({

        "title": "⛈ Weather Hazard",

        "level": hazard["level"],

        "score": hazard["score"],

        "message": hazard["message"]

    })




    # ==========================
    # RECOVERY
    # ==========================


    if feels >= 38:


        risks.append({

            "title": "🌙 Recovery",

            "level": "Important",

            "score": 70,

            "message":
            "High heat may increase fatigue. Allow recovery after activity."

        })


    else:


        risks.append({

            "title": "🌙 Recovery",

            "level": "Low",

            "score": 10,

            "message":
            "Normal recovery expected."

        })



    return risks