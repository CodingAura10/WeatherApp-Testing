
import plotly.graph_objects as go


PASTEL_TEXT = "#66565D"
PASTEL_PINK = "#D99BB5"
PASTEL_PURPLE = "#B8A4D8"
GRID_COLOR = "#F0E2E8"


# ==============================
# CHART THEME
# ==============================

def apply_chart_theme(fig):

    fig.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",

        font=dict(
            family="Nunito, sans-serif",
            color=PASTEL_TEXT,
            size=14
        ),

        title=dict(
            font=dict(
                family="Caveat, cursive",
                size=28,
                color="#BD829B"
            )
        ),

        legend=dict(
            font=dict(
                color=PASTEL_TEXT,
                size=13
            ),
            bgcolor="#FFFFFF"
        ),

        margin=dict(
            l=55,
            r=25,
            t=70,
            b=55
        ),

        hoverlabel=dict(
            bgcolor="#FFF8F5",
            font=dict(
                color=PASTEL_TEXT,
                size=13
            )
        )
    )

    fig.update_xaxes(
        showticklabels=True,
        tickfont=dict(
            color=PASTEL_TEXT,
            size=12
        ),
        title_font=dict(
            color=PASTEL_TEXT
        ),
        color=PASTEL_TEXT,
        gridcolor=GRID_COLOR,
        linecolor="#EAD5DF",
        zerolinecolor="#EAD5DF"
    )

    fig.update_yaxes(
        showticklabels=True,
        tickfont=dict(
            color=PASTEL_TEXT,
            size=12
        ),
        title_font=dict(
            color=PASTEL_TEXT
        ),
        color=PASTEL_TEXT,
        gridcolor=GRID_COLOR,
        linecolor="#EAD5DF",
        zerolinecolor="#EAD5DF"
    )

    return fig


# ==============================
# TEMPERATURE FORECAST
# ==============================

def temperature_chart(forecast):

    if not forecast:
        return go.Figure()

    dates = [
        item["time"] for item in forecast
    ]

    temperatures = [
        item["temperature"] for item in forecast
    ]

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=dates,
            y=temperatures,
            mode="lines+markers",
            name="Temperature",

            line=dict(
                color=PASTEL_PINK,
                width=3,
                shape="spline"
            ),

            marker=dict(
                size=8,
                color=PASTEL_PINK
            ),

            fill="tozeroy",
            fillcolor="rgba(217,155,181,0.12)"
        )
    )

    fig.update_layout(
        title="🌡️ Temperature Forecast",
        xaxis_title="Time",
        yaxis_title="Temperature (°C)"
    )

    return apply_chart_theme(fig)


# ==============================
# FEELS LIKE TEMPERATURE
# ==============================

def feels_like_chart(forecast):

    if not forecast:
        return go.Figure()

    dates = [
        item["time"] for item in forecast
    ]

    feels_like = [
        item["feels_like"] for item in forecast
    ]

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=dates,
            y=feels_like,
            mode="lines+markers",
            name="Feels Like",

            line=dict(
                color=PASTEL_PURPLE,
                width=3,
                shape="spline"
            ),

            marker=dict(
                size=8,
                color=PASTEL_PURPLE
            ),

            fill="tozeroy",
            fillcolor="rgba(184,164,216,0.12)"
        )
    )

    fig.update_layout(
        title="💗 Real Feel Temperature",
        xaxis_title="Time",
        yaxis_title="Feels Like (°C)"
    )

    return apply_chart_theme(fig)
