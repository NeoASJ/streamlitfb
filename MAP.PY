import pandas as pd
df = pd.read_csv(r"ml.csv")

import folium
import streamlit as st
st.dataframe(df)
from streamlit_folium import st_folium


# Make sure your DataFrame 'df' has 'latitude' and 'longitude' columns
import streamlit as st
import folium
from streamlit_folium import st_folium

CONNECTICUT_CENTER = (41.5025, -72.69997)
m = folium.Map(location=CONNECTICUT_CENTER, zoom_start=8)

for _, station in df.iterrows():
    folium.Marker(
        location=(station['latitude'], station['longitude']),
        popup=station.get('Station Name', '')  # Optional
    ).add_to(m)

st.header('EV Charging Stations in Connecticut')
st_folium(m, width=700)

