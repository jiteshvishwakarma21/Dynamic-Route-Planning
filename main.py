
from graph import Graph
from dijkstra import dijkstra
from astar import astar
from traffic_updates import handle_traffic_update


# Create road network.
city = Graph()

city.add_road("Hospital", "Junction_A", 5)
city.add_road("Hospital", "Junction_B", 8)
city.add_road("Junction_A", "Emergency_Site", 6)
city.add_road("Junction_B", "Emergency_Site", 3)


# Add coordinates.
city.set_coordinates("Hospital", 0, 0)
city.set_coordinates("Junction_A", 1, 0)
city.set_coordinates("Junction_B", 0, 1)
city.set_coordinates("Emergency_Site", 2, 0)


start = "Hospital"
destination = "Emergency_Site"


# Initial Dijkstra calculation.
print("\n========== INITIAL ROUTE ==========")

initial_result = dijkstra(city, start, destination)

print("Route:", " -> ".join(initial_result["route"]))
print("Travel time:", initial_result["distance"], "minutes")


# Initial A* calculation.
astar_result = astar(city, start, destination)

print("\n========== A* ROUTE ==========")

print("Route:", " -> ".join(astar_result["route"]))
print("Travel time:", astar_result["distance"], "minutes")


# Simulate a traffic update.
# Ambulance is currently at Hospital.
handle_traffic_update(
    city,
    "Junction_A",
    "Emergency_Site",
    15,
    "Hospital"
)
