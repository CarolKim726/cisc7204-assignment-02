"""Module 04 Lab 02: Dash Basics - HTML and Core Components."""

from pathlib import Path

import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html


# TASK 1 - Data preparation
DATA_FILE = Path(__file__).with_name("airline_data.csv")

airline_data = pd.read_csv(
    DATA_FILE,
    encoding="ISO-8859-1",
    dtype={
        "Div1Airport": str,
        "Div1TailNum": str,
        "Div2Airport": str,
        "Div2TailNum": str,
    },
)

# Use a reproducible sample, as required by the lab.
data = airline_data.sample(n=500, random_state=42)

fig = px.pie(
    data,
    values="Flights",
    names="DistanceGroup",
    title="Distance group proportion by flights",
)


# TASK 2 - Create the Dash application and layout skeleton
app = Dash(__name__)

app.layout = html.Div(
    children=[
        # TASK 3 and Practice Task - Application title
        html.H1(
            "Airline On-time Performance Dashboard",
            style={
                "textAlign": "center",
                "color": "#503D36",
                "fontSize": 50,
            },
        ),
        # TASK 4 - Application description
        html.P(
            "Proportion of distance group (250 mile distance interval group) "
            "by flights.",
            style={"textAlign": "center", "color": "#F57241"},
        ),
        # TASK 5 - Display the pie chart
        dcc.Graph(id="distance-group-pie", figure=fig),
    ]
)


# TASK 6 - Run the application
if __name__ == "__main__":
    app.run(debug=True)
