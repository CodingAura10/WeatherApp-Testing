
# ==============================
# WEATHER SENSE AI WEATHER ASSISTANT
# ==============================

import streamlit as st
import html
import pandas as pd

from weather_api import (
    get_current_weather,
    get_hourly_forecast,
    get_air_quality
)

from backend_ai.activity_engine import analyse_weather

from backend_ai.recommendation_engine import (
    generate_recommendations
)

from backend_ai.health_engine import (
    generate_health_risks
)

from backend_ai.reasoning_engine import (
    generate_ai_insight
)

from backend_ai.forecast_engine import (
    rank_activity_times
)

from visualcomponents.gauges import gauge
from visualcomponents.theme import apply_theme


# ==============================
# PAGE CONFIG
# ==============================

st.set_page_config(
    page_title="AI Weather Assistant",
    page_icon="🧠",
    layout="wide"
)

apply_theme()

st.title("🧠 AI Weather Assistant")

st.caption(
    "Turning weather data into personalised decisions"
)


# ==============================
# PASTEL MESSAGE FUNCTION
# ==============================

def pastel_box(
    message,
    background="#F4E6EC",
    text_color="#66565D"
):

    safe_message = html.escape(str(message))

    st.markdown(
        f"""
        <div style="
            background-color: {background};
            color: {text_color};
            padding: 14px 18px;
            border-radius: 15px;
            border: 1px solid #EAD5DF;
            margin: 8px 0;
            font-family: Nunito, sans-serif;
        ">
            {safe_message}
        </div>
        """,
        unsafe_allow_html=True
    )


# ==============================
# PASTEL TABLE FUNCTION
# ==============================

def pastel_table(data):

    df = pd.DataFrame(data)

    styled_df = (
        df.style
        .set_properties(**{
            "background-color": "#FFF5F8",
            "color": "#66565D",
            "border-color": "#EAD5DF",
            "font-family": "Nunito"
        })
        .set_table_styles([
            {
                "selector": "th",
                "props": [
                    ("background-color", "#F3DCE7"),
                    ("color", "#66505D"),
                    ("font-weight", "bold"),
                    ("font-family", "Nunito"),
                    ("border", "1px solid #EAD5DF")
                ]
            },
            {
                "selector": "td",
                "props": [
                    ("padding", "12px"),
                    ("border", "1px solid #EAD5DF")
                ]
            }
        ])
    )

    st.dataframe(
        styled_df,
        hide_index=True,
        use_container_width=True
    )


# ==============================
# LOCATION CHECK
# ==============================

if "city" not in st.session_state:

    pastel_box(
        "📍 Please choose a location on the Home page.",
        "#FCEEDC",
        "#765F49"
    )

    st.stop()


city = st.session_state["city"]


# ==============================
# DATA COLLECTION
# ==============================

weather = get_current_weather(city)

forecast = get_hourly_forecast(city)

air_quality = get_air_quality(city)


if weather is None:

    pastel_box(
        "⚠️ Unable to retrieve weather data.",
        "#FCEEDC",
        "#765F49"
    )

    st.stop()


# ==============================
# WEATHER VARIABLES
# ==============================

temp = weather["temperature"]

feels = weather["feels_like"]

humidity = weather["humidity"]

wind = weather["wind"]

condition = weather["condition"]


# ==============================
# ACTIVITY SELECTOR
# ==============================

st.subheader("🚶 Activity Intelligence")

activities = [
    "🏃 Running",
    "🚴 Cycling",
    "🚶 Walking",
    "🏖 Outdoor Activity",
    "✈️ Travel"
]

activity = st.selectbox(
    "Choose activity",
    activities
)


# ==============================
# ACTIVITY ANALYSIS
# ==============================

score, factors, reasons, advice, personality = analyse_weather(
    temp,
    feels,
    humidity,
    wind,
    activity
)


# ==============================
# DASHBOARD
# ==============================

col1, col2 = st.columns(2)


with col1:

    st.subheader("Current Suitability")

    st.plotly_chart(
        gauge(score),
        use_container_width=True,
        key="activity_score"
    )

    if score >= 85:

        verdict = "⭐ Excellent Conditions"

    elif score >= 70:

        verdict = "✅ Good Conditions"

    elif score >= 50:

        verdict = "⚠️ Manageable Conditions"

    else:

        verdict = "❌ Delay Recommended"

    pastel_box(
        verdict,
        "#E9F0E6",
        "#536653"
    )

    st.metric(
        "Suitability Score",
        f"{score}/100"
    )


with col2:

    st.subheader("🌤 Weather Personality")

    pastel_box(
        personality[0],
        "#EEEAF6",
        "#75658D"
    )

    st.write(personality[1])


# ==============================
# FACTOR BREAKDOWN
# ==============================

st.divider()

st.subheader("🔎 What Influenced The Score?")

for factor, impact in factors:

    if impact > 0:

        pastel_box(
            f"✨ {factor}: +{impact}",
            "#E9F0E6",
            "#536653"
        )

    else:

        pastel_box(
            f"🌷 {factor}: {impact}",
            "#FCEEDC",
            "#765F49"
        )


# ==============================
# AI EXPLANATION
# ==============================

st.subheader("🧠 AI Weather Explanation")

insight = generate_ai_insight(
    activity,
    weather,
    forecast
)

pastel_box(
    insight,
    "#EEEAF6",
    "#66565D"
)


# ==============================
# BEST TIME ANALYSIS
# ==============================

st.divider()

st.subheader("📅 Best Time For This Activity")

best = None

if forecast:

    ranked = rank_activity_times(
        forecast,
        activity
    )

    ranked = ranked[:8]

    table = []

    for item in ranked:

        table.append({
            "Time": item["time"],
            "Score": f"{item['score']}/100",
            "Temperature": f"{item['temperature']:.1f}°C"
        })

    pastel_table(table)

    best = max(
        ranked,
        key=lambda x: x["score"]
    )

    pastel_box(
        f"⭐ Best window: {best['time']} ({best['score']}/100)",
        "#E9F0E6",
        "#536653"
    )

else:

    pastel_box(
        "⚠️ Forecast unavailable.",
        "#FCEEDC",
        "#765F49"
    )


# ==============================
# HEALTH INTELLIGENCE
# ==============================

st.divider()

st.subheader("⚠️ Health & Safety Intelligence")

health = generate_health_risks(
    temp,
    feels,
    humidity,
    wind,
    activity,
    condition,
    air_quality
)

cols = st.columns(len(health))

for index, risk in enumerate(health):

    with cols[index]:

        pastel_box(
            risk["title"],
            "#F4E6EC",
            "#66565D"
        )

        st.caption(risk["level"])

        st.write(risk["message"])


# ==============================
# RECOMMENDATIONS
# ==============================

st.divider()

st.subheader("💡 Smart Recommendations")

recommendations = generate_recommendations(
    score,
    temp,
    feels,
    humidity,
    wind,
    activity,
    condition,
    air_quality,
    health,
    best
)

if best and best["score"] > score + 10:

    recommendations.append(
        f"Waiting until {best['time']} may improve comfort by "
        f"{best['score'] - score} points."
    )

for recommendation in recommendations:

    pastel_box(
        "✅ " + recommendation,
        "#EEEAF6",
        "#66565D"
    )


# ==============================
# WAIT BENEFIT
# ==============================

if best:

    st.divider()

    st.subheader("🔄 Should You Wait?")

    improvement = best["score"] - score

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(
            "Current",
            f"{score}/100"
        )

    with c2:

        st.metric(
            "Best Later",
            f"{best['score']}/100"
        )

    with c3:

        st.metric(
            "Improvement",
            f"+{max(improvement, 0)}"
        )

    if improvement > 10:

        pastel_box(
            "🌷 WeatherSense recommends waiting because conditions improve significantly.",
            "#FCEEDC",
            "#765F49"
        )

    else:

        pastel_box(
            "💗 Current conditions are already close to the best available time.",
            "#E9F0E6",
            "#536653"
        )
