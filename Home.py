
import streamlit as st

st.set_page_config(
    page_title="WeatherSense",
    page_icon="🌦️",
    layout="wide"
)

from visualcomponents.theme import apply_theme

apply_theme()


# ==============================
# PASTEL MESSAGE BOX FUNCTION
# ==============================

def pastel_message(message, background="#F4E6EC", text_color="#66565D"):

    st.markdown(
        f"""
        <div style="
            background-color: {background};
            color: {text_color};
            padding: 14px 18px;
            border-radius: 15px;
            border: 1px solid #EAD5DF;
            margin: 8px 0;
            font-family: 'Nunito', sans-serif;
        ">
            {message}
        </div>
        """,
        unsafe_allow_html=True
    )


# ==============================
# HERO SECTION
# ==============================

st.title("WeatherSense ☁️♡")
st.subheader("little forecasts, brighter days 🌷")

st.subheader(
    "AI-powered weather intelligence for smarter everyday decisions"
)

st.write(
    """
Weather affects how we travel, exercise, work, and stay safe.

WeatherSense transforms raw weather data into meaningful insights,
helping users understand environmental conditions and make better decisions.
"""
)

st.divider()


# ==============================
# LOCATION
# ==============================

st.subheader("📍 Get Started")

city = st.text_input(
    "Enter your location",
    placeholder="Example: Dubai, Sharjah, London"
)

if st.button("Analyse Weather"):

    if city:

        st.session_state["city"] = city

        pastel_message(
            f"📍 Location set to {city}",
            "#E9F0E6",
            "#536653"
        )

        pastel_message(
            "✨ Use the sidebar to explore Current Weather and AI Insights.",
            "#EEEAF6",
            "#75658D"
        )

    else:

        pastel_message(
            "📍 Please enter a location first.",
            "#FCEEDC",
            "#765F49"
        )

st.divider()


# ==============================
# FEATURES
# ==============================

st.subheader("✨ What WeatherSense Offers")

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown(
        """
### 🌤 Live Weather

Access real-time environmental information:

- 🌡️ Temperature
- 🤗 Feels-like temperature
- 💧 Humidity
- 🌬️ Wind conditions
- ☁️ Weather conditions
"""
    )

with col2:

    st.markdown(
        """
### 🧠 AI Weather Intelligence

Instead of showing numbers only:

- 💡 Explains weather impact
- 🔍 Provides reasoning
- ✨ Generates recommendations
- 🧭 Supports decisions
"""
    )

with col3:

    st.markdown(
        """
### 🚶 Activity Guidance

Understand how weather affects:

- 🏃 Running
- 🚴 Cycling
- 🚶 Walking
- 🌳 Outdoor activities
- ✈️ Travel
"""
    )

st.divider()


# ==============================
# SDG CONNECTION
# ==============================

st.markdown("""
<div style="
    background-color: #F4E6EC;
    padding: 22px;
    border-radius: 18px;
    border: 1px solid #EAD5DF;
    color: #66565D;
">

<h3 style="color: #BD829B;">🌍 SDG 3: Good Health and Well-being</h3>

<p style="color: #66565D;">
WeatherSense promotes safer decisions by helping people understand
environmental risks and adjust their activities accordingly.
</p>

<h3 style="color: #BD829B;">🌱 SDG 13: Climate Action</h3>

<p style="color: #66565D;">
By increasing awareness of changing weather patterns,
WeatherSense encourages climate awareness and adaptation.
</p>

</div>
""", unsafe_allow_html=True)

st.divider()


# ==============================
# HOW IT WORKS
# ==============================

st.subheader("⚙️ How WeatherSense Works")

steps = [

    "1️⃣ User enters a location",

    "2️⃣ Live weather data is collected",

    "3️⃣ AI-based analysis evaluates environmental conditions",

    "4️⃣ WeatherSense provides explanations and recommendations"

]

for step in steps:

    st.write(step)

st.divider()


# ==============================
# FINAL MESSAGE
# ==============================

pastel_message(
    "💗 Select a feature from the sidebar to explore WeatherSense.",
    "#F4E6EC",
    "#66565D"
)
