
import osmnx as ox
import networkx as nx
import json

print("Loading Alexandria road network...")

# Load the real car-road network
G = ox.io.load_graphml("alexandria_roads.graphml")

# Load the 20 landmarks
with open("connected_stations.json", "r", encoding="utf-8") as file:
    stations = json.load(file)

# Convert road network into an undirected graph
G = ox.convert.to_undirected(G)

# Keep the shortest distance when multiple roads connect two nodes
road_graph = {}

for node in G.nodes:
    road_graph[node] = {}

for u, v, data in G.edges(data=True):
    distance = float(data.get("length", 0))

    if v not in road_graph[u] or distance < road_graph[u][v]:
        road_graph[u][v] = distance

    if u not in road_graph[v] or distance < road_graph[v][u]:
        road_graph[v][u] = distance

# Save the landmark-to-road-node mapping
landmarks = {
    name: info["node_id"]
    for name, info in stations.items()
}

print("\nNetwork ready!")
print("Road nodes:", len(road_graph))
print("Landmarks:", len(landmarks))
print("Road connections:", sum(len(v) for v in road_graph.values()) // 2)

print("\nLandmarks:")
for name, node in landmarks.items():
    print(f"{name}: {node}")
