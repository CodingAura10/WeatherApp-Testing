
import streamlit as st


def apply_theme():

    st.markdown(
        """
        <style>

        @import url('https://fonts.googleapis.com/css2?family=Caveat:wght@500;600;700&family=Nunito:wght@400;500;600;700;800&display=swap');

        /* MAIN APP */
        .stApp {
            background: #FFF8F5 !important;
            color: #66565D !important;
            font-family: 'Nunito', sans-serif !important;
        }

        .block-container {
            max-width: 1150px;
            padding-top: 2.5rem;
            padding-bottom: 3rem;
        }

        /* HEADINGS */
        h1, h2, h3,
        [data-testid="stMarkdownContainer"] h1,
        [data-testid="stMarkdownContainer"] h2,
        [data-testid="stMarkdownContainer"] h3 {
            font-family: 'Caveat', cursive !important;
            color: #BD829B !important;
            font-weight: 700 !important;
        }

        h1 { font-size: 4rem !important; }
        h2 { font-size: 3rem !important; }
        h3 { font-size: 2.4rem !important; }

        /* GENERAL TEXT */
        p, li, label, .stMarkdown {
            font-family: 'Nunito', sans-serif !important;
            color: #66565D !important;
        }

        /* SIDEBAR */
        [data-testid="stSidebar"] {
            background: #F5E8ED !important;
        }

        [data-testid="stSidebar"] * {
            color: #66565D !important;
        }

        /* BUTTONS */
        .stButton > button {
            background: #EBCAD8 !important;
            color: #755365 !important;
            border: 1px solid #E5BFD0 !important;
            border-radius: 25px !important;
            font-family: 'Nunito', sans-serif !important;
            font-weight: 800 !important;
            padding: 0.65rem 1.4rem !important;
        }

        .stButton > button:hover {
            background: #DDB2C4 !important;
            color: #604657 !important;
        }

        /* TEXT INPUTS */
        .stTextInput input,
        .stTextArea textarea,
        .stNumberInput input,
        [data-baseweb="input"] input {
            background: #FFFDFB !important;
            color: #66565D !important;
            -webkit-text-fill-color: #66565D !important;
            border: 1px solid #EAD5DF !important;
            border-radius: 14px !important;
        }

        /* DROPDOWNS */
        [data-baseweb="select"] > div {
            background: #FFFDFB !important;
            border: 1px solid #EAD5DF !important;
            border-radius: 14px !important;
        }

        [data-baseweb="select"] span,
        [data-baseweb="select"] input {
            color: #66565D !important;
            -webkit-text-fill-color: #66565D !important;
        }

        /* STREAMLIT ALERTS */
        [data-testid="stAlert"] {
            background: #F4E6EC !important;
            border: 1px solid #EAD5DF !important;
            border-radius: 16px !important;
        }

        [data-testid="stAlert"] p,
        [data-testid="stAlert"] span {
            color: #66565D !important;
        }

        /* SUCCESS */
        [data-testid="stAlert"][kind="success"] {
            background: #E9F0E6 !important;
        }

        /* WARNING */
        [data-testid="stAlert"][kind="warning"] {
            background: #FCEEDC !important;
        }

        /* INFO */
        [data-testid="stAlert"][kind="info"] {
            background: #EEEAF6 !important;
        }

        /* EXPANDERS */
        [data-testid="stExpander"] {
            background: #FFFDFB !important;
            border: 1px solid #EAD5DF !important;
            border-radius: 16px !important;
        }

        [data-testid="stExpander"] summary,
        [data-testid="stExpander"] p {
            color: #66565D !important;
        }

        /* METRIC CARDS */
        [data-testid="stMetric"] {
            background: #F8EEF2 !important;
            border: 1px solid #F0E2E8 !important;
            border-radius: 20px !important;
            padding: 18px !important;
            box-shadow: 0 4px 15px rgba(190,130,155,0.07);
        }

        [data-testid="stMetricLabel"],
        [data-testid="stMetricValue"] {
            color: #66565D !important;
        }

        /* CONTAINERS */
        [data-testid="stVerticalBlockBorderWrapper"] {
            background: #FFFDFB !important;
            border: 1px solid #EAD5DF !important;
            border-radius: 18px !important;
        }

        /* CHART BACKGROUNDS */
        [data-testid="stPlotlyChart"],
        [data-testid="stVegaLiteChart"] {
            background: #FFFFFF !important;
            border-radius: 20px !important;
            padding: 10px !important;
        }

        /* DIVIDERS */
        hr {
            border-color: #EADCE2 !important;
        }

        </style>
        """,
        unsafe_allow_html=True
    )
