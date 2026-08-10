import streamlit as st

from weather_api import (
    get_current_weather,
    get_hourly_forecast
)

from visualcomponents.forecast_charts import (
    temperature_chart,
    feels_like_chart
)

from backend_ai.forecast_engine import (
    analyse_forecast,
    find_best_time
)


st.set_page_config(
    page_title="Current Weather",
    page_icon="🌤️",
    layout="wide"
)


st.title("🌤️ Current Weather")



# ==============================
# CHECK LOCATION
# ==============================

if "city" not in st.session_state:

    st.warning(
        "Please choose a location on the Home page."
    )

    st.stop()



city = st.session_state["city"]



# ==============================
# GET DATA
# ==============================

weather = get_current_weather(city)


forecast = get_hourly_forecast(city)



if weather is None:

    st.error(
        "Unable to retrieve weather data."
    )

    st.stop()



# ==============================
# COMFORT SCORE
# ==============================

def calculate_comfort(temp, feels_like, humidity, wind):

    score = 100

    reasons = []


    if temp > 38:

        score -= 30

        reasons.append(
            "Extreme temperature"
        )


    elif temp > 33:

        score -= 18

        reasons.append(
            "High temperature"
        )


    elif temp > 28:

        score -= 8

        reasons.append(
            "Warm conditions"
        )



    if feels_like - temp > 4:

        score -= 15

        reasons.append(
            "Humidity makes it feel hotter"
        )



    if humidity > 75:

        score -= 12

        reasons.append(
            "Very humid"
        )


    elif humidity > 60:

        score -= 6

        reasons.append(
            "Moderate humidity"
        )



    if wind > 20:

        score += 6

        reasons.append(
            "Cooling wind"
        )



    score = max(
        0,
        min(100, score)
    )


    return score, reasons



# ==============================
# WEATHER VALUES
# ==============================

temp = weather["temperature"]

feels = weather["feels_like"]

humidity = weather["humidity"]

wind = weather["wind"]

condition = weather["condition"]



comfort, reasons = calculate_comfort(

    temp,

    feels,

    humidity,

    wind

)



# ==============================
# CURRENT CONDITIONS
# ==============================

st.subheader(
    f"📍 {city}"
)


col1, col2 = st.columns(2)



with col1:


    st.subheader(
        "Current Conditions"
    )


    st.metric(
        "🌡 Temperature",
        f"{temp:.1f} °C"
    )


    st.metric(
        "🔥 Feels Like",
        f"{feels:.1f} °C"
    )


    st.metric(
        "💧 Humidity",
        f"{humidity}%"
    )


    st.metric(
        "💨 Wind",
        f"{wind:.1f} km/h"
    )


    st.metric(
        "☁️ Condition",
        condition
    )



with col2:


    st.subheader(
        "Comfort Intelligence"
    )


    st.metric(
        "Comfort Score",
        f"{comfort}/100"
    )



    if comfort >= 80:

        st.success(
            "Comfortable"
        )


    elif comfort >= 60:

        st.info(
            "Manageable"
        )


    elif comfort >= 40:

        st.warning(
            "Uncomfortable"
        )


    else:

        st.error(
            "High Risk"
        )



    st.write(
        "### Why?"
    )


    for reason in reasons:

        st.write(
            "•",
            reason
        )



# ==============================
# FORECAST SECTION
# ==============================

st.divider()


st.subheader(
    "📈 Weather Timeline"
)



if forecast:


    st.plotly_chart(

        temperature_chart(forecast),

        use_container_width=True,

        key="temperature_chart"

    )


    st.plotly_chart(

        feels_like_chart(forecast),

        use_container_width=True,

        key="feels_like_chart"

    )


else:


    st.warning(
        "Forecast data unavailable."
    )
    
