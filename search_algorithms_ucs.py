
import json
import heapq
from collections import deque
from time import perf_counter

with open("landmark_graph.json", "r", encoding="utf-8") as file:
    data = json.load(file)

graph = {node: [] for node in data["nodes"]}

for edge in data["edges"]:
    start = edge["start"]
    end = edge["end"]
    distance = edge["distance_km"]

    graph[start].append((end, distance))
    graph[end].append((start, distance))

# الطرق المغلقة
closed_roads = set()


def close_road(start, end):
    closed_roads.add(frozenset((start, end)))


def open_road(start, end):
    closed_roads.discard(frozenset((start, end)))


def is_road_closed(start, end):
    return frozenset((start, end)) in closed_roads


def bfs(start, goal):
    queue = deque([[start]])
    visited = {start}
    expanded = 0

    while queue:
        path = queue.popleft()
        current = path[-1]
        expanded += 1

        if current == goal:
            return path, expanded

        for neighbor, _ in graph[current]:
            if is_road_closed(current, neighbor):
                continue

            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None, expanded


def ucs(start, goal):
    queue = [(0, start, [start])]
    best_cost = {start: 0}
    expanded = 0

    while queue:
        cost, current, path = heapq.heappop(queue)

        if cost > best_cost[current]:
            continue

        expanded += 1

        if current == goal:
            return path, cost, expanded

        for neighbor, distance in graph[current]:
            if is_road_closed(current, neighbor):
                continue

            new_cost = cost + distance

            if new_cost < best_cost.get(neighbor, float("inf")):
                best_cost[neighbor] = new_cost

                heapq.heappush(
                    queue,
                    (new_cost, neighbor, path + [neighbor])
                )

    return None, float("inf"), expanded


def print_results(start, goal):
    print("\n========== BFS ==========")

    t1 = perf_counter()
    bfs_path, bfs_expanded = bfs(start, goal)
    bfs_time = (perf_counter() - t1) * 1000

    if bfs_path:
        print("Path:", " -> ".join(bfs_path))

        bfs_cost = 0
        for i in range(len(bfs_path) - 1):
            for neighbor, distance in graph[bfs_path[i]]:
                if neighbor == bfs_path[i + 1]:
                    bfs_cost += distance
                    break

        print(f"Path Cost: {bfs_cost:.3f} km")
    else:
        print("No path found!")

    print("Expanded Nodes:", bfs_expanded)
    print(f"Runtime: {bfs_time:.4f} ms")

    print("\n========== UCS ==========")

    t1 = perf_counter()
    ucs_path, ucs_cost, ucs_expanded = ucs(start, goal)
    ucs_time = (perf_counter() - t1) * 1000

    if ucs_path:
        print("Path:", " -> ".join(ucs_path))
        print(f"Path Cost: {ucs_cost:.3f} km")
    else:
        print("No path found!")

    print("Expanded Nodes:", ucs_expanded)
    print(f"Runtime: {ucs_time:.4f} ms")


if __name__ == "__main__":
    start = "Misr"
    goal = "Abu Qir"

    # تجربة قبل إغلاق الطرق
    print("========== BEFORE CLOSING ROADS ==========")
    print_results(start, goal)

    # إغلاق طريق للتجربة
    close_road("Misr", "Bab Sharq")

    print("\n\n========== AFTER CLOSING ROAD ==========")
    print("Closed Road: Misr <-> Bab Sharq")

    print_results(start, goal)
