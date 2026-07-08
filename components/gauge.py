import plotly.graph_objects as go


def create_gauge(score):

    fig = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=score,

            title={

                "text":

                "<b>Password Strength</b>"

            },

            gauge={

                "axis":{

                    "range":[0,4]

                },

                "bar":{

                    "color":"#00F5A0"

                },

                "steps":[

                    {

                    "range":[0,1],

                    "color":"#ff3b30"

                    },

                    {

                    "range":[1,2],

                    "color":"#ff9500"

                    },

                    {

                    "range":[2,3],

                    "color":"#FFD60A"

                    },

                    {

                    "range":[3,4],

                    "color":"#30D158"

                    }

                ]

            }

        )

    )

    fig.update_layout(

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        font=dict(

            color="white",

            size=18

        ),

        margin=dict(

            l=10,

            r=10,

            t=80,

            b=10

        ),

        height=500

    )

    return fig