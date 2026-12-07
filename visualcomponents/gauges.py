
import plotly.graph_objects as go


def gauge(value):

    fig = go.Figure(
        go.Indicator(
            mode="gauge",
            value=value,

            title={
                "text": "Current Suitability",
                "font": {
                    "family": "Caveat",
                    "size": 25,
                    "color": "#BD829B"
                }
            },

            gauge={
                "axis": {
                    "range": [0, 100],
                    "tickwidth": 1,
                    "tickcolor": "#66565D",
                    "tickfont": {
                        "color": "#66565D"
                    }
                },

                "bar": {
                    "color": "#D99AB5"
                },

                "bgcolor": "#FFFFFF",
                "borderwidth": 2,
                "bordercolor": "#F0E2E8",

                "steps": [
                    {
                        "range": [0, 40],
                        "color": "#F8DADA"
                    },
                    {
                        "range": [40, 70],
                        "color": "#FCECCF"
                    },
                    {
                        "range": [70, 100],
                        "color": "#DDEBDD"
                    }
                ]
            }
        )
    )

    fig.update_layout(
        height=250,

        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",

        font={
            "family": "Nunito",
            "color": "#66565D"
        },

        margin=dict(
            l=20,
            r=20,
            t=50,
            b=20
        )
    )

    return fig
