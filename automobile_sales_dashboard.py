"""Final Module 05 dashboard: automobile sales statistics."""

from pathlib import Path

from dash import Dash, Input, Output, dcc, html
import pandas as pd
import plotly.express as px


DATA_PATH = Path(__file__).with_name("historical_automobile_sales.csv")
MONTH_ORDER = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    """Load the local course dataset without altering the source CSV."""
    frame = pd.read_csv(path)
    frame["Year"] = frame["Year"].astype(int)
    frame["Month"] = pd.Categorical(frame["Month"], categories=MONTH_ORDER, ordered=True)
    return frame


data = load_data()
year_list = sorted(data["Year"].unique().tolist())

dropdown_options = [
    {"label": "Yearly Statistics", "value": "Yearly Statistics"},
    {"label": "Recession Period Statistics", "value": "Recession Period Statistics"},
]

# TASK 2.1 Create a Dash application and give it a meaningful title
app = Dash(__name__)
app.title = "Automobile Sales Statistics Dashboard"

app.layout = html.Div(
    [
        html.H1(
            "Automobile Sales Statistics Dashboard",
            style={"textAlign": "center", "color": "#503D36", "fontSize": 28},
        ),
        # TASK 2.2 Add drop-down menus to your dashboard with appropriate titles and options
        html.Div(
            [
                html.Label("Select Statistics:", style={"fontWeight": "bold"}),
                dcc.Dropdown(
                    id="dropdown-statistics",
                    options=dropdown_options,
                    value="Yearly Statistics",
                    placeholder="Select a report type",
                    clearable=False,
                    style={"width": "80%", "fontSize": 18},
                ),
            ],
            style={"marginBottom": "16px"},
        ),
        html.Div(
            [
                html.Label("Select Year:", style={"fontWeight": "bold"}),
                dcc.Dropdown(
                    id="select-year",
                    options=[{"label": year, "value": year} for year in year_list],
                    value=year_list[0],
                    clearable=False,
                    style={"width": "220px", "fontSize": 18},
                ),
            ],
            style={"marginBottom": "24px"},
        ),
        # TASK 2.3 Add a division for output display with appropriate id and classname property
        html.Div(
            id="output-container",
            className="chart-grid",
            style={"display": "flex", "flexDirection": "column"},
        ),
    ],
    style={"maxWidth": "1400px", "margin": "0 auto", "padding": "20px"},
)


# TASK 2.4 Creating Callbacks Define the callback function to update the input container based on the selected statistics and the output container
@app.callback(Output("select-year", "disabled"), Input("dropdown-statistics", "value"))
def update_input_container(selected_statistics: str) -> bool:
    """Enable year selection only for the yearly report."""
    return selected_statistics != "Yearly Statistics"


def chart_row(left_chart: dcc.Graph, right_chart: dcc.Graph) -> html.Div:
    """Arrange two charts in one responsive row."""
    return html.Div(
        className="chart-item",
        children=[
            html.Div(left_chart, style={"width": "50%", "minWidth": "480px"}),
            html.Div(right_chart, style={"width": "50%", "minWidth": "480px"}),
        ],
        style={"display": "flex", "flexWrap": "wrap"},
    )


@app.callback(
    Output("output-container", "children"),
    Input("dropdown-statistics", "value"),
    Input("select-year", "value"),
)
def update_output_container(selected_statistics: str, input_year: int):
    """Build the four charts required for the selected report."""
    # TASK 2.5 Create and display graphs for Recession Report Statistics
    if selected_statistics == "Recession Period Statistics":
        recession_data = data[data["Recession"] == 1]

        yearly_rec = recession_data.groupby("Year", as_index=False)["Automobile_Sales"].mean()
        chart1 = dcc.Graph(
            figure=px.line(
                yearly_rec,
                x="Year",
                y="Automobile_Sales",
                markers=True,
                title="Average Automobile Sales over Recession Periods",
                labels={"Automobile_Sales": "Average Automobile Sales"},
            )
        )

        average_sales = recession_data.groupby("Vehicle_Type", as_index=False)["Automobile_Sales"].mean()
        chart2 = dcc.Graph(
            figure=px.bar(
                average_sales,
                x="Vehicle_Type",
                y="Automobile_Sales",
                title="Average Automobile Sales by Vehicle Type during Recessions",
                labels={"Vehicle_Type": "Vehicle Type", "Automobile_Sales": "Average Automobile Sales"},
            )
        )

        expenditure = recession_data.groupby("Vehicle_Type", as_index=False)["Advertising_Expenditure"].sum()
        chart3 = dcc.Graph(
            figure=px.pie(
                expenditure,
                values="Advertising_Expenditure",
                names="Vehicle_Type",
                title="Advertising Expenditure Share by Vehicle Type during Recessions",
            )
        )

        unemployment = recession_data.groupby(
            ["unemployment_rate", "Vehicle_Type"], as_index=False
        )["Automobile_Sales"].mean()
        chart4 = dcc.Graph(
            figure=px.bar(
                unemployment,
                x="unemployment_rate",
                y="Automobile_Sales",
                color="Vehicle_Type",
                barmode="group",
                title="Effect of Unemployment Rate on Vehicle Type and Sales",
                labels={
                    "unemployment_rate": "Unemployment Rate (%)",
                    "Automobile_Sales": "Average Automobile Sales",
                },
            )
        )

        return [chart_row(chart1, chart2), chart_row(chart3, chart4)]

    # TASK 2.6 Create and display graphs for Yearly Report Statistics
    if selected_statistics == "Yearly Statistics" and input_year is not None:
        yearly_data = data[data["Year"] == input_year]

        all_year_sales = data.groupby("Year", as_index=False)["Automobile_Sales"].mean()
        chart1 = dcc.Graph(
            figure=px.line(
                all_year_sales,
                x="Year",
                y="Automobile_Sales",
                markers=True,
                title="Average Automobile Sales by Year",
                labels={"Automobile_Sales": "Average Automobile Sales"},
            )
        )

        monthly_sales = (
            yearly_data.groupby("Month", observed=True, as_index=False)["Automobile_Sales"]
            .sum()
            .sort_values("Month")
        )
        chart2 = dcc.Graph(
            figure=px.line(
                monthly_sales,
                x="Month",
                y="Automobile_Sales",
                markers=True,
                title=f"Total Monthly Automobile Sales in {input_year}",
                labels={"Automobile_Sales": "Total Automobile Sales"},
                category_orders={"Month": MONTH_ORDER},
            )
        )

        vehicle_sales = yearly_data.groupby("Vehicle_Type", as_index=False)["Automobile_Sales"].mean()
        chart3 = dcc.Graph(
            figure=px.bar(
                vehicle_sales,
                x="Vehicle_Type",
                y="Automobile_Sales",
                title=f"Average Vehicles Sold by Vehicle Type in {input_year}",
                labels={"Vehicle_Type": "Vehicle Type", "Automobile_Sales": "Average Automobile Sales"},
            )
        )

        yearly_expenditure = yearly_data.groupby("Vehicle_Type", as_index=False)["Advertising_Expenditure"].sum()
        chart4 = dcc.Graph(
            figure=px.pie(
                yearly_expenditure,
                values="Advertising_Expenditure",
                names="Vehicle_Type",
                title=f"Advertising Expenditure by Vehicle Type in {input_year}",
            )
        )

        return [chart_row(chart1, chart2), chart_row(chart3, chart4)]

    return html.Div("Select a report type to display the charts.")


if __name__ == "__main__":
    app.run(debug=True)
