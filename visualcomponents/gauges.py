import plotly.graph_objects as go



def gauge(value):

    fig = go.Figure(

        go.Indicator(

            mode="gauge",

            value=value,

            gauge={

                "axis": {
                    "range": [0, 100],
                    "tickwidth": 1
                },

                "bar": {
                    "color": "#2E86C1"
                },

                "steps": [

                    {
                        "range": [0, 40],
                        "color": "#ffcccc"
                    },

                    {
                        "range": [40, 70],
                        "color": "#fff2cc"
                    },

                    {
                        "range": [70, 100],
                        "color": "#ccffcc"
                    }

                ]

            }

        )
    )


    fig.update_layout(

        height=250,

        margin=dict(

            l=20,

            r=20,

            t=40,

            b=20

        )

    )


    return fig
    