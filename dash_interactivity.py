"""Module 04 Lab 03: interactive airline delay line chart."""

from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html


# TASK 1 - Read the data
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


# TASK 2 - Create the Dash application and layout
app = Dash(__name__)

app.layout = html.Div(
    children=[
        html.H1(
            "Airline Performance Dashboard",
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
        dcc.Graph(id="line-plot"),
    ]
)


# TASK 3 - Update the chart whenever the entered year changes
@app.callback(
    Output(component_id="line-plot", component_property="figure"),
    Input(component_id="input-year", component_property="value"),
)
def get_graph(entered_year):
    """Return average monthly arrival delay for the selected year."""
    selected_year = 2010 if entered_year is None else int(entered_year)
    year_data = airline_data[airline_data["Year"] == selected_year]
    line_data = year_data.groupby("Month")["ArrDelay"].mean().reset_index()

    fig = go.Figure(
        data=go.Scatter(
            x=line_data["Month"],
            y=line_data["ArrDelay"],
            mode="lines",
            marker=dict(color="green"),
        )
    )
    fig.update_layout(
        title="Month vs Average Flight Delay Time",
        xaxis_title="Month",
        yaxis_title="ArrDelay",
    )
    return fig


if __name__ == "__main__":
    app.run(debug=True)
