
import json
from collections import deque

# Load graph
with open("landmark_graph.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# Build adjacency list
graph = {node: [] for node in data["nodes"]}

for edge in data["edges"]:
    start = edge["start"]
    end = edge["end"]
    distance = edge["distance_km"]

    graph[start].append((end, distance))
    graph[end].append((start, distance))


def bfs(start, goal):
    queue = deque([[start]])
    visited = {start}
    expanded_nodes = 0

    while queue:
        path = queue.popleft()
        current = path[-1]

        expanded_nodes += 1

        if current == goal:
            return {
                "path": path,
                "expanded_nodes": expanded_nodes
            }

        for neighbor, distance in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None


# Test BFS
if __name__ == "__main__":
    start = "Misr"
    goal = "Abu Qir"

    result = bfs(start, goal)

    print("========== BFS RESULT ==========")

    if result:
        print("Path:", " -> ".join(result["path"]))
        print("Expanded Nodes:", result["expanded_nodes"])
    else:
        print("No route found.")
