import pandas as pd
import plotly.express as px

# Load the confirmed cases CSV
confirmed = pd.read_csv("time_series_covid19_confirmed_global.csv")

# Get the latest date column
latest_date = confirmed.columns[-1]

# Select relevant columns
confirmed_latest = confirmed[['Country/Region', 'Lat', 'Long', latest_date]]

# Group by country (summing cases, averaging coordinates)
confirmed_latest = confirmed_latest.groupby('Country/Region').agg({
    'Lat': 'mean',
    'Long': 'mean',
    latest_date: 'sum'
}).reset_index()

# Plot the map
fig = px.scatter_geo(
    confirmed_latest,
    lat='Lat',
    lon='Long',
    size=latest_date,
    color=latest_date,
    hover_name='Country/Region',
    title=f'COVID-19 Confirmed Cases ({latest_date})',
    projection="natural earth"
)
fig.show()
