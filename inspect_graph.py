
import json
import networkx as nx

with open("landmark_graph.json", "r", encoding="utf-8") as file:
    data = json.load(file)

G = nx.Graph()

for node in data["nodes"]:
    G.add_node(node)

for edge in data["edges"]:
    G.add_edge(
        edge["start"],
        edge["end"],
        weight=edge["distance_km"]
    )

print("========== GRAPH REPORT ==========")

print("Nodes:", G.number_of_nodes())
print("Edges:", G.number_of_edges())
print("Connected:", nx.is_connected(G))
print("Connected components:", nx.number_connected_components(G))

print("\nNode degrees:")
for node, degree in sorted(G.degree(), key=lambda x: x[1]):
    print(f"{node}: {degree}")

print("\n10 longest connections:")
edges = sorted(
    G.edges(data=True),
    key=lambda x: x[2]["weight"],
    reverse=True
)

for u, v, data in edges[:10]:
    print(f"{u} -> {v}: {data['weight']} km")

print("\n10 shortest connections:")
for u, v, data in edges[-10:][::-1]:
    print(f"{u} -> {v}: {data['weight']} km")
