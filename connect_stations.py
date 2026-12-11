
import osmnx as ox
import json

print("Loading road network...")

G = ox.io.load_graphml("alexandria_roads.graphml")

with open("stations_coordinates.json", "r", encoding="utf-8") as file:
    stations = json.load(file)

connected_stations = {}

print("\nConnecting stations to road network...\n")

for name, info in stations.items():

    lat = info["latitude"]
    lon = info["longitude"]

    # Find nearest road node
    node = ox.distance.nearest_nodes(
        G,
        X=lon,
        Y=lat
    )

    node_data = G.nodes[node]

    # Calculate distance between station and road node
    distance = ox.distance.great_circle(
        lat,
        lon,
        node_data["y"],
        node_data["x"]
    )

    connected_stations[name] = {
        "node_id": int(node),
        "latitude": lat,
        "longitude": lon,
        "road_node_latitude": node_data["y"],
        "road_node_longitude": node_data["x"],
        "distance_to_road_m": round(distance, 2)
    }

    print(f"{name}: Connected | Distance: {distance:.2f} m")

with open("connected_stations.json", "w", encoding="utf-8") as file:
    json.dump(
        connected_stations,
        file,
        ensure_ascii=False,
        indent=4
    )

print("\nFinished!")
print("Connected stations:", len(connected_stations))
print("Saved as: connected_stations.json")
