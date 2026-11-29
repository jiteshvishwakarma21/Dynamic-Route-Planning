
import math


class Graph:
    def __init__(self):
        self.adjacency_list = {}
        self.coordinates = {}

    def add_location(self, location):
        if not isinstance(location, str) or not location.strip():
            raise ValueError("Invalid location name.")

        if location not in self.adjacency_list:
            self.adjacency_list[location] = {}

    def set_coordinates(self, location, x, y):
        if location not in self.adjacency_list:
            raise ValueError("Location does not exist.")

        if any(isinstance(value, bool) or not isinstance(value, (int, float))
               or not math.isfinite(value) for value in (x, y)):
            raise ValueError("Coordinates must be finite numbers.")

        self.coordinates[location] = (x, y)

    def add_road(self, source, destination, travel_time):
        if not isinstance(source, str) or not source.strip():
            raise ValueError("Invalid source.")

        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("Invalid destination.")

        if (isinstance(travel_time, bool)
                or not isinstance(travel_time, (int, float))
                or not math.isfinite(travel_time)
                or travel_time <= 0):
            raise ValueError("Travel time must be positive and finite.")

        self.add_location(source)
        self.add_location(destination)

        self.adjacency_list[source][destination] = travel_time

    def update_road(self, source, destination, new_travel_time):
        if source not in self.adjacency_list:
            raise ValueError("Source does not exist.")

        if destination not in self.adjacency_list[source]:
            raise ValueError("Road does not exist.")

        self.add_road(source, destination, new_travel_time)

    def remove_road(self, source, destination):
        if source not in self.adjacency_list:
            raise ValueError("Source does not exist.")

        if destination not in self.adjacency_list[source]:
            raise ValueError("Road does not exist.")

        del self.adjacency_list[source][destination]

    def get_neighbors(self, location):
        if location not in self.adjacency_list:
            raise ValueError("Location does not exist.")

        return self.adjacency_list[location].items()

    def get_locations(self):
        return list(self.adjacency_list.keys())

    def display_graph(self):
        print("\n========== ROAD NETWORK ==========")

        for location, roads in self.adjacency_list.items():
            print(f"\n{location}:")

            if roads:
                for destination, travel_time in roads.items():
                    print(f"  -> {destination} ({travel_time} minutes)")
            else:
                print("  No outgoing roads")

        print("\n==================================")
