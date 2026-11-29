
from dijkstra import dijkstra


def handle_traffic_update(
    graph,
    source,
    destination,
    new_travel_time,
    current_location
):
    """
    Update road travel time and recalculate
    the shortest route from the current location.
    """

    print("\n========== TRAFFIC UPDATE ==========")

    # Update the road.
    graph.update_road(
        source,
        destination,
        new_travel_time
    )

    print(
        f"Updated road: {source} -> {destination}"
    )

    print(
        f"New travel time: {new_travel_time} minutes"
    )

    # Recalculate from the ambulance's current location.
    result = dijkstra(
        graph,
        current_location,
        destination
    )

    print("\nRECALCULATED ROUTE")

    if result["route"] is None:
        print("No available route to destination.")
    else:
        print("New route:", " -> ".join(result["route"]))
        print(
            "New total travel time:",
            result["distance"],
            "minutes"
        )

    print("====================================")

    return result
