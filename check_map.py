
import json
import folium

with open("stations_coordinates.json", "r", encoding="utf-8") as file:
    stations = json.load(file)

alex_map = folium.Map(
    location=[31.2001, 29.9187],
    zoom_start=12,
    tiles=None
)

# Esri street map
folium.TileLayer(
    tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
    attr="Tiles &copy; Esri",
    name="Esri Street Map",
    overlay=False,
    control=True
).add_to(alex_map)

for name, info in stations.items():
    folium.Marker(
        location=[info["latitude"], info["longitude"]],
        popup=f"{name}<br>{info['latitude']}, {info['longitude']}",
        tooltip=name,
        icon=folium.Icon(color="blue", icon="map-marker")
    ).add_to(alex_map)

folium.LayerControl().add_to(alex_map)

alex_map.save("stations_map.html")

print("Map created successfully!")
print("Total stations:", len(stations))
