
import json
import networkx as nx

with open("candidate_routes.json", "r", encoding="utf-8") as file:
    routes = json.load(file)

with open("connected_stations.json", "r", encoding="utf-8") as file:
    stations = json.load(file)

K = 3

neighbors = {name: [] for name in stations}

for route in routes.values():
    start = route["start"]
    end = route["end"]
    distance = route["distance_km"]

    neighbors[start].append((distance, end))
    neighbors[end].append((distance, start))

G = nx.Graph()
G.add_nodes_from(stations.keys())

# Connect each landmark to its 3 nearest landmarks
for start, options in neighbors.items():
    options.sort()

    for distance, end in options[:K]:
        G.add_edge(
            start,
            end,
            distance_km=distance
        )

print("========== GRAPH V4 REPORT ==========")
print("Landmarks:", G.number_of_nodes())
print("Connections:", G.number_of_edges())
print("Connected:", nx.is_connected(G))
print("Components:", nx.number_connected_components(G))

print("\nConnections:")
for u, v, data in sorted(
    G.edges(data=True),
    key=lambda x: x[2]["distance_km"]
):
    print(f"{u} <-> {v}: {data['distance_km']} km")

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

with open("landmark_graph.json", "w", encoding="utf-8") as file:
    json.dump(output, file, ensure_ascii=False, indent=4)

print("\nSaved: landmark_graph.json")
