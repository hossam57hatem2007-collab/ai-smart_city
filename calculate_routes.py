
import osmnx as ox
import networkx as nx
import json

print("Loading road network...")

G = ox.io.load_graphml("alexandria_roads.graphml")

with open("connected_stations.json", "r", encoding="utf-8") as file:
    stations = json.load(file)

names = list(stations.keys())
routes = {}

print("\nCalculating candidate routes...")

for i, start in enumerate(names):
    start_node = stations[start]["node_id"]

    for end in names[i + 1:]:
        end_node = stations[end]["node_id"]

        try:
            distance = nx.shortest_path_length(
                G,
                start_node,
                end_node,
                weight="length"
            )

            routes[f"{start}|{end}"] = {
                "start": start,
                "end": end,
                "distance_km": round(distance / 1000, 3)
            }

        except nx.NetworkXNoPath:
            print(f"No road route: {start} -> {end}")

    print(f"Completed: {start}")

with open("candidate_routes.json", "w", encoding="utf-8") as file:
    json.dump(routes, file, ensure_ascii=False, indent=4)

print("\nFinished!")
print("Candidate routes:", len(routes))
print("Saved: candidate_routes.json")
