"""Module 04 Lab 03 practice: interactive destination-state bar chart."""

from pathlib import Path

import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html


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


app = Dash(__name__)

app.layout = html.Div(
    children=[
        html.H1(
            "Total number of flights to the destination state split by "
            "reporting airline",
            style={
                "textAlign": "center",
                "color": "#503D36",
                "fontSize": 40,
            },
        ),
        html.Div(
            [
                "Input Year: ",
                dcc.Input(
                    id="input-year",
                    value=2010,
                    type="number",
                    style={"height": "50px", "fontSize": 35},
                ),
            ],
            style={"fontSize": 40},
        ),
        html.Br(),
        html.Br(),
        dcc.Graph(id="bar-plot"),
    ]
)


@app.callback(
    Output(component_id="bar-plot", component_property="figure"),
    Input(component_id="input-year", component_property="value"),
)
def get_graph(entered_year):
    """Return total flights by destination state and reporting airline."""
    selected_year = 2010 if entered_year is None else int(entered_year)
    year_data = airline_data[airline_data["Year"] == selected_year]
    bar_data = (
        year_data.groupby(["DestState", "Reporting_Airline"])["Flights"]
        .sum()
        .reset_index()
    )

    return px.bar(
        bar_data,
        x="DestState",
        y="Flights",
        color="Reporting_Airline",
        barmode="group",
        title=(
            "Total number of flights to the destination state split by "
            "reporting airline"
        ),
    )


if __name__ == "__main__":
    app.run(debug=True)
