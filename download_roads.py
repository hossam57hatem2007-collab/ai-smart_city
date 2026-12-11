
import osmnx as ox

print("Downloading Alexandria road network...")

# Cache downloaded data to avoid unnecessary repeated requests
ox.settings.use_cache = True
ox.settings.log_console = True

# Download the driving road network
G = ox.graph.graph_from_place(
    "Alexandria, Egypt",
    network_type="drive",
    simplify=True,
    retain_all=True
)

# Save the road network
ox.io.save_graphml(G, filepath="alexandria_roads.graphml")

print("\nDownload completed!")
print("Road nodes:", len(G.nodes))
print("Road edges:", len(G.edges))
print("Saved as: alexandria_roads.graphml")
