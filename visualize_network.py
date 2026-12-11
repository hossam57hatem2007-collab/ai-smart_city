
import json
import osmnx as ox
import networkx as nx
import folium

print("Loading files...")

# Load road network
G = ox.io.load_graphml("alexandria_roads.graphml")

# Load stations
with open("connected_stations.json", "r", encoding="utf-8") as f:
    stations = json.load(f)

# Load selected landmark graph
with open("landmark_graph.json", "r", encoding="utf-8") as f:
    graph_data = json.load(f)

# Load original calculated routes
with open("candidate_routes.json", "r", encoding="utf-8") as f:
    routes = json.load(f)

# Match each pair of landmarks to its original route
route_lookup = {
    frozenset((route["start"], route["end"])): route
    for route in routes.values()
}

# Create map
m = folium.Map(
    location=[31.20, 29.92],
    zoom_start=12,
    tiles=None
)

folium.TileLayer(
    tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
    attr="Esri World Street Map",
    name="Street Map"
).add_to(m)

# Draw road routes
print("Drawing road connections...")

for edge in graph_data["edges"]:
    start = edge["start"]
    end = edge["end"]

    route = route_lookup[frozenset((start, end))]

    source = stations[route["start"]]["node_id"]
    target = stations[route["end"]]["node_id"]

    path = nx.shortest_path(
        G,
        source=source,
        target=target,
        weight="length"
    )

    coordinates = [
        [G.nodes[node]["y"], G.nodes[node]["x"]]
        for node in path
    ]

    folium.PolyLine(
        coordinates,
        color="blue",
        weight=3,
        opacity=0.7,
        tooltip=f"{start} - {end}: {edge['distance_km']} km"
    ).add_to(m)

# Add landmark markers
print("Adding landmarks...")

for name, info in stations.items():
    folium.Marker(
        location=[info["latitude"], info["longitude"]],
        tooltip=name,
        popup=f"<b>{name}</b>",
        icon=folium.Icon(
            color="red",
            icon="map-marker"
        )
    ).add_to(m)

folium.LayerControl().add_to(m)

# Save map
m.save("landmark_network_map.html")

print("\nMap created successfully!")
print("File: landmark_network_map.html")
