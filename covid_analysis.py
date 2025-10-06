import pandas as pd
import plotly.express as px

# Load data
confirmed = pd.read_csv('time_series_covid19_confirmed_global.csv')
deaths = pd.read_csv('time_series_covid19_deaths_global.csv')

# Group by country
confirmed_country = confirmed.drop(columns=['Lat', 'Long', 'Province/State']).groupby('Country/Region').sum()
deaths_country = deaths.drop(columns=['Lat', 'Long', 'Province/State']).groupby('Country/Region').sum()

# Transpose to get dates as rows
confirmed_country = confirmed_country.T
deaths_country = deaths_country.T

# Example: Plot global confirmed cases over time for top 5 countries
top_countries = confirmed_country.iloc[-1].sort_values(ascending=False).head(100).index
fig = px.line(confirmed_country[top_countries], title='Top 5 Countries - Confirmed COVID-19 Cases Over Time')
fig.show()
