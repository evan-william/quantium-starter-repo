"""Sales dashboard for the Pink Morsel dataset."""

from pathlib import Path

from dash import Dash, Input, Output, dcc, html
import pandas as pd
import plotly.express as px


app = Dash(__name__, title="Pink Morsel Visualiser")
DATA_PATH = Path(__file__).with_name("formatted_data.csv")
df = pd.read_csv(DATA_PATH, parse_dates=["date"])
REGIONS = ("all", "north", "east", "south", "west")
ACCENT = "#8c2450"

app.layout = html.Main(
    className="dashboard",
    children=[
        html.Header([
            html.H1("Pink Morsel Visualiser"),
            html.P("Daily sales across Soul Foods regions."),
        ]),
        html.Fieldset([
            html.Legend("Region"),
            dcc.RadioItems(
                id="region-filter",
                options=[
                    {"label": "All regions" if region == "all" else region.title(), "value": region}
                    for region in REGIONS
                ],
                value="all",
                className="region-options",
            ),
        ]),
        html.Section(
            className="chart-panel",
            children=[
                html.H2("Sales by day"),
                dcc.Graph(id="sales-line-chart", responsive=True),
            ],
        ),
    ],
)


@app.callback(Output("sales-line-chart", "figure"), Input("region-filter", "value"))
def update_graph(selected_region):
    region = selected_region if selected_region in REGIONS else "all"
    sales = df if region == "all" else df[df["region"] == region]
    daily = sales.groupby("date", as_index=False)["sales"].sum()

    fig = px.line(
        daily,
        x="date",
        y="sales",
        template="plotly_white",
        color_discrete_sequence=[ACCENT],
        labels={"sales": "Daily sales (USD)", "date": "Date"},
    )
    fig.add_vline(x="2021-01-15", line_dash="dash", line_color="#777377")
    fig.update_layout(
        margin={"l": 12, "b": 12, "t": 14, "r": 20},
        hovermode="x unified",
        font={"family": "system-ui, sans-serif"},
    )
    fig.update_yaxes(tickprefix="$", rangemode="tozero")
    return fig


if __name__ == "__main__":
    app.run()
