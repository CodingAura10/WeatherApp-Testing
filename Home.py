import streamlit as st


st.set_page_config(
    page_title="WeatherSense",
    page_icon="🌦️",
    layout="wide"
)


# ==============================
# HERO SECTION
# ==============================

st.title("🌦️ WeatherSense")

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

        st.success(
            f"Location set to {city}"
        )

        st.info(
            "Use the sidebar to explore Current Weather and AI Insights."
        )

    else:

        st.warning(
            "Please enter a location first."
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

- Temperature
- Feels-like temperature
- Humidity
- Wind conditions
- Weather conditions
"""
    )



with col2:

    st.markdown(
        """
### 🧠 AI Weather Intelligence

Instead of showing numbers only:

- Explains weather impact
- Provides reasoning
- Generates recommendations
- Supports decisions
"""
    )



with col3:

    st.markdown(
        """
### 🚶 Activity Guidance

Understand how weather affects:

- Running
- Cycling
- Walking
- Outdoor activities
- Travel
"""
    )



st.divider()



# ==============================
# SDG CONNECTION
# ==============================

st.subheader("🌍 Sustainability Impact")


st.info(
    """
**SDG 3: Good Health and Well-being**

WeatherSense promotes safer decisions by helping people understand
environmental risks and adjust their activities accordingly.


**SDG 13: Climate Action**

By increasing awareness of changing weather patterns,
WeatherSense encourages climate awareness and adaptation.
"""
)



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


st.success(
    "Select a feature from the sidebar to explore WeatherSense."
)
