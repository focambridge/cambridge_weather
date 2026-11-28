import requests
import pandas as pd
import plotly.graph_objects as go

params = {
    "latitude": 52.2053,
    "longitude": 0.1218,
    "timezone": "Europe/London",
    "daily": [
    "temperature_2m_max",
    "temperature_2m_min",
    "temperature_2m_mean",
    "apparent_temperature_max",
    "apparent_temperature_min",
    "precipitation_sum",
    "rain_sum",
    "snowfall_sum",
    "precipitation_hours",
    "precipitation_probability_max",
    "wind_speed_10m_max",
    "wind_gusts_10m_max",
    "wind_direction_10m_dominant",
    "sunshine_duration",
    "daylight_duration",
    "shortwave_radiation_sum",
    "et0_fao_evapotranspiration"
],
    "past_days": 365
}

r = requests.get("https://archive-api.open-meteo.com/v1/archive", params=params)
data = r.json()

df = pd.DataFrame(data["daily"])
df["time"] = pd.to_datetime(df["time"])
df.set_index("time", inplace=True)
print(df.head())
fig = go.Figure([
    go.Scatter(x=df.index, y=df["temperature_2m_max"], name="Max", line=dict(color="red", width=1)),
    go.Scatter(x=df.index, y=df["temperature_2m_min"], name="Min", fill="tonexty", line=dict(color="blue", width=1)),
    go.Scatter(x=df.index, y=df["temperature_2m_mean"], name="Mean", line=dict(color="orange", width=2))
])
fig.update_layout(title="Cambridge Temperature Range — Past Year")
fig.show()

fig = go.Figure(go.Barpolar(
    r=df["wind_speed_10m_max"],
    theta=df["wind_direction_10m_dominant"],
    marker_color=df["wind_speed_10m_max"],
    marker_colorscale="Viridis"
))
fig.update_layout(title="Wind Rose — Cambridge")
fig.show()
