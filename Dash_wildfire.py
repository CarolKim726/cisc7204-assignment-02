"""Interactive dashboard for the Module 05 wildfire practice project."""

from pathlib import Path

import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html


DATA_PATH = Path(__file__).with_name("Historical_Wildfires.csv")
REGION_OPTIONS = {
    "New South Wales": "NSW",
    "Northern Territory": "NT",
    "Queensland": "QL",
    "South Australia": "SA",
    "Tasmania": "TA",
    "Victoria": "VI",
    "Western Australia": "WA",
}


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    """Load the course data and derive calendar fields used by the charts."""
    data = pd.read_csv(path)
    dates = pd.to_datetime(data["Date"], errors="raise")
    data["Year"] = dates.dt.year
    data["Month_num"] = dates.dt.month
    data["Month"] = dates.dt.month_name().str[:3]
    return data


df = load_data()
available_years = sorted(df["Year"].dropna().astype(int).unique())

app = Dash(__name__)
app.title = "Australia Wildfire Dashboard"

# TASK 1: Add the title to the dashboard.
app.layout = html.Div(
    [
        html.H1(
            "Australia Wildfire Dashboard",
            style={
                "textAlign": "center",
                "color": "#503D36",
                "fontSize": 26,
            },
        ),
        # TASK 2: Add the region radio items and year dropdown below the title.
        html.Div(
            [
                html.Label("Select Region", style={"fontWeight": "bold"}),
                dcc.RadioItems(
                    id="region",
                    options=[
                        {"label": label, "value": code}
                        for label, code in REGION_OPTIONS.items()
                    ],
                    value="NSW",
                    inline=True,
                    labelStyle={"marginRight": "16px"},
                ),
            ],
            style={"marginBottom": "20px"},
        ),
        html.Div(
            [
                html.Label("Select Year", style={"fontWeight": "bold"}),
                dcc.Dropdown(
                    id="year",
                    options=[{"label": str(year), "value": year} for year in available_years],
                    value=2005,
                    clearable=False,
                    style={"width": "180px"},
                ),
            ],
            style={"marginBottom": "20px"},
        ),
        # TASK 3: Add two empty divisions for the graph outputs.
        html.Div(
            [
                html.Div(id="plot1", style={"width": "50%"}),
                html.Div(id="plot2", style={"width": "50%"}),
            ],
            style={"display": "flex", "flexWrap": "wrap"},
        ),
    ],
    style={"maxWidth": "1250px", "margin": "0 auto", "padding": "20px"},
)


# TASK 4: Add the output and input components to the callback decorator.
@app.callback(
    Output("plot1", "children"),
    Output("plot2", "children"),
    Input("region", "value"),
    Input("year", "value"),
)
# TASK 5: Add the callback function that creates and returns both charts.
def update_charts(region: str, year: int):
    """Return monthly fire-area and fire-pixel charts for the selection."""
    filtered = df[(df["Region"] == region) & (df["Year"] == year)].copy()

    monthly = (
        filtered.groupby(["Month_num", "Month"], as_index=False)
        .agg(
            Average_estimated_fire_area=("Estimated_fire_area", "mean"),
            Average_fire_pixel_count=("Count", "mean"),
        )
        .sort_values("Month_num")
    )

    region_name = next(
        (label for label, code in REGION_OPTIONS.items() if code == region),
        region,
    )

    area_figure = px.pie(
        monthly,
        values="Average_estimated_fire_area",
        names="Month",
        title=f"Monthly Average Estimated Fire Area in {region_name} ({year})",
        hole=0.25,
    )
    area_figure.update_traces(textposition="inside", textinfo="percent+label")

    count_figure = px.bar(
        monthly,
        x="Month",
        y="Average_fire_pixel_count",
        title=f"Monthly Average Fire Pixel Count in {region_name} ({year})",
        labels={
            "Month": "Month",
            "Average_fire_pixel_count": "Average Count of Fire Pixels",
        },
        color_discrete_sequence=["#d95f02"],
    )
    count_figure.update_layout(xaxis={"categoryorder": "array", "categoryarray": monthly["Month"].tolist()})

    return dcc.Graph(figure=area_figure), dcc.Graph(figure=count_figure)


if __name__ == "__main__":
    app.run(debug=True)
