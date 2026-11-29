
import heapq


def dijkstra(graph, start, destination):
    """
    Find the shortest route using Dijkstra's algorithm.

    Returns:
        route: Shortest route as a list of locations.
        distance: Minimum travel time.
        explored_vertices: Number of finalized vertices.
        queue_pushes: Number of priority queue insertions.
        queue_pops: Number of priority queue removals.
    """

    # Validate starting and destination locations.
    if start not in graph.adjacency_list:
        raise ValueError("Starting location does not exist.")

    if destination not in graph.adjacency_list:
        raise ValueError("Destination location does not exist.")

    # Initialize distances.
    distances = {
        location: float("inf")
        for location in graph.get_locations()
    }

    # Store previous locations to reconstruct the route.
    previous = {
        location: None
        for location in graph.get_locations()
    }

    distances[start] = 0

    # Min-heap priority queue.
    priority_queue = [(0, start)]

    queue_pushes = 1
    queue_pops = 0
    explored_vertices = 0

    while priority_queue:

        # Remove the location with the smallest distance.
        current_distance, current_location = heapq.heappop(
            priority_queue
        )

        queue_pops += 1

        # Ignore outdated priority queue entries.
        if current_distance > distances[current_location]:
            continue

        explored_vertices += 1

        # Destination has been finalized.
        if current_location == destination:
            break

        # Examine neighbouring locations.
        for neighbour, travel_time in graph.get_neighbors(
            current_location
        ):

            new_distance = current_distance + travel_time

            # Check whether a shorter route is found.
            if new_distance < distances[neighbour]:

                distances[neighbour] = new_distance
                previous[neighbour] = current_location

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbour)
                )

                queue_pushes += 1

    # Check whether destination is reachable.
    if distances[destination] == float("inf"):
        return {
            "route": None,
            "distance": float("inf"),
            "explored_vertices": explored_vertices,
            "queue_pushes": queue_pushes,
            "queue_pops": queue_pops
        }

    # Reconstruct the shortest route.
    route = []
    current = destination

    while current is not None:
        route.append(current)
        current = previous[current]

    route.reverse()

    return {
        "route": route,
        "distance": distances[destination],
        "explored_vertices": explored_vertices,
        "queue_pushes": queue_pushes,
        "queue_pops": queue_pops
    }
