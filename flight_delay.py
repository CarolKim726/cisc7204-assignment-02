"""Module 04 Lab 04: flight delay time statistics dashboard."""

from pathlib import Path

import pandas as pd
import plotly.express as px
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


# TASK 2 and TASK 3 - Create and populate the dashboard layout
app = Dash(__name__)


def build_layout(
    title="Flight Delay Time Statistics",
    title_size=30,
):
    """Build the five-chart layout, allowing the practice title to be reused."""
    return html.Div(
        children=[
            html.H1(
                title,
                style={
                    "textAlign": "center",
                    "color": "#503D36",
                    "fontSize": title_size,
                },
            ),
            html.Div(
                [
                    "Input Year: ",
                    dcc.Input(
                        id="input-year",
                        value=2010,
                        type="number",
                        style={"height": "35px", "fontSize": 30},
                    ),
                ],
                style={"fontSize": 30},
            ),
            html.Br(),
            html.Br(),
            # Segment 1
            html.Div(
                [
                    html.Div(
                        dcc.Graph(id="carrier-plot"),
                        style={"width": "50%"},
                    ),
                    html.Div(
                        dcc.Graph(id="weather-plot"),
                        style={"width": "50%"},
                    ),
                ],
                style={"display": "flex"},
            ),
            # Segment 2
            html.Div(
                [
                    html.Div(
                        dcc.Graph(id="nas-plot"),
                        style={"width": "50%"},
                    ),
                    html.Div(
                        dcc.Graph(id="security-plot"),
                        style={"width": "50%"},
                    ),
                ],
                style={"display": "flex"},
            ),
            # Segment 3
            html.Div(
                dcc.Graph(id="late-plot"),
                style={"width": "65%"},
            ),
        ]
    )


app.layout = build_layout()


# TASK 4 - Supporting computation function
def compute_info(data, entered_year):
    """Compute monthly delay averages by reporting airline for one year."""
    selected_year = 2010 if entered_year is None else int(entered_year)
    year_data = data[data["Year"] == selected_year]
    grouping = ["Month", "Reporting_Airline"]

    avg_carrier = year_data.groupby(grouping)["CarrierDelay"].mean().reset_index()
    avg_weather = year_data.groupby(grouping)["WeatherDelay"].mean().reset_index()
    avg_nas = year_data.groupby(grouping)["NASDelay"].mean().reset_index()
    avg_security = (
        year_data.groupby(grouping)["SecurityDelay"].mean().reset_index()
    )
    avg_late = (
        year_data.groupby(grouping)["LateAircraftDelay"].mean().reset_index()
    )

    return avg_carrier, avg_weather, avg_nas, avg_security, avg_late


# TASK 5 and TASK 6 - Multi-output callback
@app.callback(
    [
        Output(component_id="carrier-plot", component_property="figure"),
        Output(component_id="weather-plot", component_property="figure"),
        Output(component_id="nas-plot", component_property="figure"),
        Output(component_id="security-plot", component_property="figure"),
        Output(component_id="late-plot", component_property="figure"),
    ],
    Input(component_id="input-year", component_property="value"),
)
def get_graph(entered_year):
    """Return the five flight-delay figures for the selected year."""
    avg_carrier, avg_weather, avg_nas, avg_security, avg_late = compute_info(
        airline_data,
        entered_year,
    )

    carrier_fig = px.line(
        avg_carrier,
        x="Month",
        y="CarrierDelay",
        color="Reporting_Airline",
        title="Average carrier delay time (minutes) by airline",
    )
    weather_fig = px.line(
        avg_weather,
        x="Month",
        y="WeatherDelay",
        color="Reporting_Airline",
        title="Average weather delay time (minutes) by airline",
    )
    nas_fig = px.line(
        avg_nas,
        x="Month",
        y="NASDelay",
        color="Reporting_Airline",
        title="Average NAS delay time (minutes) by airline",
    )
    security_fig = px.line(
        avg_security,
        x="Month",
        y="SecurityDelay",
        color="Reporting_Airline",
        title="Average security delay time (minutes) by airline",
    )
    late_fig = px.line(
        avg_late,
        x="Month",
        y="LateAircraftDelay",
        color="Reporting_Airline",
        title="Average late aircraft delay time (minutes) by airline",
    )

    return carrier_fig, weather_fig, nas_fig, security_fig, late_fig


if __name__ == "__main__":
    app.run(debug=True)
