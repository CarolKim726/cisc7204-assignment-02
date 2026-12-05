"""Module 04 Lab 04 practice task with the updated dashboard title."""

from flight_delay import app, build_layout


# Practice Task - Update the title and its font size, then relaunch the app.
app.layout = build_layout(
    title="Flight Details Statistics Dashboard",
    title_size=35,
)


if __name__ == "__main__":
    app.run(debug=True)
