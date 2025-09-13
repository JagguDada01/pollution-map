"""
India PM2.5 Pollution Map Dashboard (Dash + Plotly)

Note:
- This project is **partially done** due to time constraints.
- The PM2.5 values are **randomly generated** and do not represent real pollution data.
- Each city is labeled on the map and shows its State and PM2.5 value on hover.
- This is intended as a **demo/prototype**. Real data integration is needed for full functionality.
"""

import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd
import random

# -----------------------------
# Load your city coordinates CSV
# -----------------------------
df_cities = pd.read_csv("cord_.csv")

# Renaming columns to standard names
df_cities = df_cities.rename(columns={
    "city": "City",
    "lat": "Latitude",
    "lng": "Longitude",
    "admin_name": "State"
})

# Keep only relevant columns
df_cities = df_cities[["City", "State", "Latitude", "Longitude"]]

# -----------------------------
# Generate sample PM2.5 values 
# -----------------------------
df_cities["PM2.5"] = [random.randint(30, 350) for _ in range(len(df_cities))]

# -----------------------------
# Plotly Mapbox scatter map
# -----------------------------
fig = px.scatter_mapbox(
    df_cities,
    lat="Latitude",
    lon="Longitude",
    hover_name="City",
    hover_data={"PM2.5": True, "State": True},
    color="PM2.5",
    size="PM2.5",
    color_continuous_scale="RdYlGn",
    size_max=20,
    zoom=4.5,
    height=900,
    text="City"  
)

fig.update_traces(textposition="top center")  

fig.update_layout(
    mapbox_style="open-street-map",
    mapbox_center={"lat": 22.0, "lon": 80.0},
    margin={"r":0,"t":0,"l":0,"b":0},
    title="India PM2.5 Pollution Map by City"
)

# -----------------------------
# Dash App
# -----------------------------
app = dash.Dash(__name__)
app.layout = html.Div([
    html.H1("India Air Pollution Map (PM2.5)", style={'textAlign': 'center'}),
    dcc.Graph(figure=fig, style={'height': '90vh', 'width': '100%'})
])

if __name__ == '__main__':
    app.run(debug=True)
