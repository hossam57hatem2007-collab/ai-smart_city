
import osmnx as ox
import networkx as nx
import json

print("Loading road network...")

G = ox.io.load_graphml("alexandria_roads.graphml")

with open("connected_stations.json", "r", encoding="utf-8") as file:
    stations = json.load(file)

landmarks = {
    name: info["node_id"]
    for name, info in stations.items()
}

# Build a graph between landmarks.
# An edge exists only if the two landmarks are directly
# connected by a road without passing another landmark.
landmark_graph = nx.Graph()

for name in landmarks:
    landmark_graph.add_node(name)

print("Checking direct road connections...")

names = list(landmarks.keys())

for i, start in enumerate(names):
    start_node = landmarks[start]

    for end in names[i + 1:]:
        end_node = landmarks[end]

        # Find shortest road distance between the landmarks
        try:
            path = nx.shortest_path(
                G,
                start_node,
                end_node,
                weight="length"
            )

            # Check whether another landmark is between them
            other_landmarks = {
                node: name
                for name, node in landmarks.items()
                if name not in (start, end)
            }

            intermediate = [
                other_landmarks[node]
                for node in path[1:-1]
                if node in other_landmarks
            ]

            if not intermediate:
                distance = nx.path_weight(
                    G, path, weight="length"
                ) / 1000

                landmark_graph.add_edge(
                    start,
                    end,
                    distance_km=round(distance, 3)
                )

                print(f"{start} <-> {end}: {distance:.3f} km")

        except nx.NetworkXNoPath:
            continue

# Save the graph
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

print("\nGraph completed!")
print("Landmarks:", landmark_graph.number_of_nodes())
print("Direct connections:", landmark_graph.number_of_edges())
print("Saved as landmark_graph.json")
