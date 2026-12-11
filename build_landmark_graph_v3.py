
import json
import networkx as nx

with open("candidate_routes.json", "r", encoding="utf-8") as file:
    routes = json.load(file)

with open("connected_stations.json", "r", encoding="utf-8") as file:
    stations = json.load(file)

G = nx.Graph()

G.add_nodes_from(stations.keys())

MAX_DISTANCE = 5.0

for route in routes.values():
    start = route["start"]
    end = route["end"]
    distance = route["distance_km"]

    if distance <= MAX_DISTANCE:
        G.add_edge(
            start,
            end,
            distance_km=distance
        )

print("========== GRAPH V3 REPORT ==========")
print("Landmarks:", G.number_of_nodes())
print("Connections:", G.number_of_edges())
print("Connected:", nx.is_connected(G))
print("Components:", nx.number_connected_components(G))

for component in nx.connected_components(G):
    if len(component) < G.number_of_nodes():
        print("Disconnected group:", sorted(component))

output = {
    "nodes": list(G.nodes),
    "edges": [
        {
            "start": u,
            "end": v,
            "distance_km": data["distance_km"]
        }
        for u, v, data in G.edges(data=True)
    ]
}

with open("landmark_graph_v3.json", "w", encoding="utf-8") as file:
    json.dump(output, file, ensure_ascii=False, indent=4)

print("\nSaved: landmark_graph_v3.json")
