import streamlit as st
import folium
from streamlit_folium import st_folium

st.set_page_config(
    page_title="Alexandria Smart Navigator",
    layout="wide"
)

st.title("Alexandria Smart City Navigator")
st.write("Interactive Map of Alexandria, Egypt")

alexandria_location = [31.2001, 29.9187]

city_map = folium.Map(
    location=alexandria_location,
    zoom_start=12
)

folium.Marker(
    location=alexandria_location,
    popup="Alexandria City Center",
    tooltip="Alexandria"
).add_to(city_map)

st_folium(city_map, width=None, height=600)
