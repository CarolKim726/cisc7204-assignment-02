# CISC7204 Assignment 02 — Data Visualization with Python

Coursework portfolio of **Wang Yatong** · University of Macau · 2026.

## Questions and methods
How can immigration trends, airline operations, wildfire activity and automobile sales be communicated clearly with statistical charts, geospatial maps and interactive dashboards? The five modules cover pandas preprocessing, Matplotlib/Seaborn, Folium, word clouds/waffle charts, Plotly and Dash.

## Contents and setup
The flat repository layout contains the supplied personal `for WYT/Forum Uploads` notebooks, readable dashboard Python source, required local CSV/GeoJSON inputs, two sets of extracted preview figures, and the submitted dashboard ZIP workspaces. Duplicate classmate copies, screenshot-automation tooling and caches are omitted.

```bash
python -m pip install -r requirements.txt
jupyter notebook
```

Run the root-level notebooks from top to bottom. Original network dataset links remain, so some notebook cells require internet access. Local dashboard scripts have their CSVs alongside them. Launch one dashboard at a time, for example:

```bash
python automobile_sales_dashboard.py
python Dash_wildfire.py
python flight_delay.py
```

Open the localhost address printed by Dash. These are local Python servers; uploading their code does not deploy a running dashboard to GitHub Pages. `flight_details.py` imports `flight_delay.py`, both supplied under their working import-compatible names. Original submitted ZIPs are also retained as evidence.

## Recorded visual results
Notebook outputs show the original computed visualizations. In the final exercise, automobile sales are compared across yearly and recession views; the practice project explores regional and monthly wildfire patterns. Numeric findings should be read from the notebook outputs for the selected data/period rather than generalized to all populations.

![Final project output](final-figure-01.png)
![Wildfire practice output](practice-figure-01.png)

## Limitations and status
Teaching datasets and aggregated charts do not establish causal effects. External data/map endpoints may change. Prepared notebook JSON and script syntax are validated; full re-execution of all labs is not claimed. Website publication and genuine peer review are pending separately.

## Credits and data permissions
See [DATA_SOURCES.md](DATA_SOURCES.md). Teaching templates and datasets remain attributable to their providers; original notices are retained. Packaging and documentation were prepared with AI assistance.
