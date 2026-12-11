
import json

with open("candidate_routes.json", "r", encoding="utf-8") as file:
    routes = json.load(file)

sorted_routes = sorted(
    routes.values(),
    key=lambda route: route["distance_km"]
)

print("Total routes:", len(routes))
print("\n10 shortest routes:")

for route in sorted_routes[:10]:
    print(
        f"{route['start']} -> {route['end']}: "
        f"{route['distance_km']} km"
    )

print("\n10 longest routes:")

for route in sorted_routes[-10:]:
    print(
        f"{route['start']} -> {route['end']}: "
        f"{route['distance_km']} km"
    )
