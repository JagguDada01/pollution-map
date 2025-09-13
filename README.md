🌍 India Pollution Map Dashboard (Dash + Plotly)
📌 Problem Statement
Air pollution levels vary significantly across different cities in India.
Tabular pollution data alone cannot reveal spatial insights effectively.
This project visualizes PM2.5 levels on a geospatial map of India so users can easily identify highly polluted areas and compare regions.
🚀 Features
Interactive map of India with city-level pollution values.
Cities are displayed as colored points (red = high pollution, green = low).
Hover tooltip shows city name, state, and PM2.5 value.
Dashboard built with Dash + Plotly for interactivity.
Extensible to include other pollutants (PM10, NO2, Ozone, etc.).


🛠 Installation Instructions
1️⃣ Clone the Repository
```
git clone https://github.com/JagguDada01/pollution-map.git
cd pollution-map
```

2️⃣ Create Virtual Environment (recommended)
Mac/Linux
```
python3 -m venv venv
source venv/bin/activate
```
3️⃣ Install Dependencies
```
pip install dash plotly pandas
```
▶️ Run the Application
```
python3 raw_pollution_map.py
```
