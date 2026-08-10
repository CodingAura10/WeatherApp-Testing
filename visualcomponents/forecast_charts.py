
import plotly.graph_objects as go


def temperature_chart(forecast):

    times = []

    temperatures = []

    for item in forecast:

        times.append(
            item["time"]
        )

        temperatures.append(
            item["temperature"]
        )

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=list(times),

            y=list(temperatures),

            mode="lines+markers",

            name="Temperature"

        )

    )

    fig.update_layout(

        title="🌡 Temperature Trend",

        xaxis_title="Time",

        yaxis_title="°C",

        height=350

    )

    return fig


def feels_like_chart(forecast):

    times = []

    feels = []

    for item in forecast:

        times.append(
            item["time"]
        )

        feels.append(
            item["feels_like"]
        )

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=list(times),

            y=list(feels),

            mode="lines+markers",

            name="Feels Like"

        )

    )

    fig.update_layout(

        title="🔥 Real Feel Temperature",

        xaxis_title="Time",

        yaxis_title="°C",

        height=350

    )

    return fig

