
import osmnx as ox
import networkx as nx
import json
import heapq

print("Loading Alexandria road network...")

G = ox.io.load_graphml("alexandria_roads.graphml")
G = ox.convert.to_undirected(G)

# Convert road network to a simple weighted graph
roads = nx.Graph()
roads.add_nodes_from(G.nodes)

for u, v, data in G.edges(data=True):
    distance = float(data.get("length", 0))

    if not roads.has_edge(u, v):
        roads.add_edge(u, v, weight=distance)
    else:
        roads[u][v]["weight"] = min(
            roads[u][v]["weight"], distance
        )

with open("connected_stations.json", "r", encoding="utf-8") as file:
    stations = json.load(file)

landmarks = {
    name: info["node_id"]
    for name, info in stations.items()
}

print("Assigning road nodes to nearest landmarks...")

# Multi-source Dijkstra
distances = {}
owners = {}
queue = []

for name, node in landmarks.items():
    distances[node] = 0
    owners[node] = name
    heapq.heappush(queue, (0, name, node))

while queue:
    distance, name, node = heapq.heappop(queue)

    if distance > distances.get(node, float("inf")):
        continue

    for neighbor, data in roads[node].items():
        new_distance = distance + data["weight"]

        if new_distance < distances.get(neighbor, float("inf")):
            distances[neighbor] = new_distance
            owners[neighbor] = name

            heapq.heappush(
                queue,
                (new_distance, name, neighbor)
            )

print("Finding neighboring landmark areas...")

connections = {}

for u, v, data in roads.edges(data=True):
    name_u = owners.get(u)
    name_v = owners.get(v)

    if name_u is None or name_v is None or name_u == name_v:
        continue

    pair = tuple(sorted((name_u, name_v)))

    # Estimated road distance between the two landmark centers
    total_distance = (
        distances[u] + data["weight"] + distances[v]
    )

    if pair not in connections:
        connections[pair] = total_distance
    else:
        connections[pair] = min(
            connections[pair], total_distance
        )

# Build final graph
landmark_graph = nx.Graph()
landmark_graph.add_nodes_from(landmarks.keys())

for (start, end), distance in connections.items():
    landmark_graph.add_edge(
        start,
        end,
        distance_km=round(distance / 1000, 3)
    )

output = {
    "nodes": list(landmark_graph.nodes),
    "edges": [
        {
            "start": u,
            "end": v,
            "distance_km": data["distance_km"]
        }
        for u, v, data in landmark_graph.edges(data=True)
    ]
}

with open("landmark_graph.json", "w", encoding="utf-8") as file:
    json.dump(output, file, ensure_ascii=False, indent=4)

print("\n========== NEW GRAPH REPORT ==========")
print("Landmarks:", landmark_graph.number_of_nodes())
print("Connections:", landmark_graph.number_of_edges())
print("Connected:", nx.is_connected(landmark_graph))

print("\nConnections:")
for u, v, data in sorted(
    landmark_graph.edges(data=True),
    key=lambda x: x[2]["distance_km"]
):
    print(f"{u} <-> {v}: {data['distance_km']} km")

print("\nSaved as landmark_graph.json")
