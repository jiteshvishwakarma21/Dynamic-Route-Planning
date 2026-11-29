
import heapq
import math


def calculate_heuristic_scale(graph):
    """
    Calculate a safe lower bound on travel time
    per coordinate unit.
    """

    if len(graph.coordinates) != len(graph.adjacency_list):
        return 0

    ratios = []

    for source, roads in graph.adjacency_list.items():
        for destination, travel_time in roads.items():

            source_position = graph.coordinates[source]
            destination_position = graph.coordinates[destination]

            road_distance = math.dist(
                source_position,
                destination_position
            )

            if road_distance > 0:
                ratios.append(travel_time / road_distance)

    if not ratios:
        return 0

    return min(ratios)


def astar(graph, start, destination, heuristic_scale=None):
    """
    Find the shortest route using A*.

    If heuristic_scale is supplied, preprocessing is skipped.
    This is useful for measuring search-only execution time.
    """

    if start not in graph.adjacency_list:
        raise ValueError("Starting location does not exist.")

    if destination not in graph.adjacency_list:
        raise ValueError("Destination location does not exist.")

    # Calculate heuristic scale only when not supplied.
    if heuristic_scale is None:
        heuristic_scale = calculate_heuristic_scale(graph)

    def heuristic(location):

        if heuristic_scale == 0:
            return 0

        return heuristic_scale * math.dist(
            graph.coordinates[location],
            graph.coordinates[destination]
        )

    # Initialize distance scores.
    g_scores = {
        location: float("inf")
        for location in graph.get_locations()
    }

    previous = {
        location: None
        for location in graph.get_locations()
    }

    g_scores[start] = 0

    # Priority queue: (f_score, g_score, location).
    priority_queue = [
        (heuristic(start), 0, start)
    ]

    queue_pushes = 1
    queue_pops = 0
    explored_vertices = 0

    while priority_queue:

        f_score, current_distance, current = heapq.heappop(
            priority_queue
        )

        queue_pops += 1

        # Ignore outdated entries.
        if current_distance > g_scores[current]:
            continue

        explored_vertices += 1

        if current == destination:
            break

        for neighbour, travel_time in graph.get_neighbors(current):

            new_distance = current_distance + travel_time

            if new_distance < g_scores[neighbour]:

                g_scores[neighbour] = new_distance
                previous[neighbour] = current

                new_f_score = (
                    new_distance + heuristic(neighbour)
                )

                heapq.heappush(
                    priority_queue,
                    (new_f_score, new_distance, neighbour)
                )

                queue_pushes += 1

    # Destination is unreachable.
    if g_scores[destination] == float("inf"):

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
        "distance": g_scores[destination],
        "explored_vertices": explored_vertices,
        "queue_pushes": queue_pushes,
        "queue_pops": queue_pops
    }
