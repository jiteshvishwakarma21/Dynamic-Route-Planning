
import csv
import random
import statistics
import time
import tracemalloc
from collections import defaultdict

from graph import Graph
from dijkstra import dijkstra
from astar import astar, calculate_heuristic_scale


# Experimental configuration.
GRID_SIZES = [10, 20, 30, 40]
RANDOM_SEEDS = [11, 22, 33, 44, 55]
REPEATS = 11

RAW_FILE = "results/benchmark_raw_results.csv"
SUMMARY_FILE = "results/benchmark_summary.csv"


def generate_city(size, seed):
    """Generate a reproducible grid-based road network."""

    graph = Graph()
    rng = random.Random(seed)

    # Create locations and coordinates.
    for row in range(size):
        for column in range(size):

            location = f"R{row}_C{column}"

            graph.add_location(location)

            graph.set_coordinates(
                location,
                column,
                row
            )

    # Add directed roads.
    for row in range(size):
        for column in range(size):

            current = f"R{row}_C{column}"

            neighbours = [
                (row + 1, column),
                (row - 1, column),
                (row, column + 1),
                (row, column - 1)
            ]

            for next_row, next_column in neighbours:

                if (
                    0 <= next_row < size
                    and 0 <= next_column < size
                ):

                    neighbour = f"R{next_row}_C{next_column}"

                    travel_time = rng.randint(2, 10)

                    graph.add_road(
                        current,
                        neighbour,
                        travel_time
                    )

    return graph


def measure_time(function):
    """Measure one execution without memory tracing."""

    start_time = time.perf_counter()

    result = function()

    end_time = time.perf_counter()

    elapsed_ms = (end_time - start_time) * 1000

    return result, elapsed_ms


def measure_peak_memory(function):
    """
    Measure peak memory allocated during one execution.

    The graph already exists before tracing starts.
    """

    tracemalloc.start()

    try:
        result = function()

        current_memory, peak_memory = (
            tracemalloc.get_traced_memory()
        )

    finally:
        tracemalloc.stop()

    return result, peak_memory / 1024


def run_repeated_measurements(
    graph,
    start,
    destination,
    heuristic_scale
):
    """Measure both algorithms repeatedly."""

    measurements = []

    # Define the search functions.
    dijkstra_search = lambda: dijkstra(
        graph,
        start,
        destination
    )

    astar_search = lambda: astar(
        graph,
        start,
        destination,
        heuristic_scale=heuristic_scale
    )

    astar_end_to_end = lambda: astar(
        graph,
        start,
        destination
    )

    # Separate preprocessing measurement.
    preprocessing_times = []

    for _ in range(REPEATS):

        _, elapsed = measure_time(
            lambda: calculate_heuristic_scale(graph)
        )

        preprocessing_times.append(elapsed)

    preprocessing_median = statistics.median(
        preprocessing_times
    )

    # Warm-up calls are excluded from reported measurements.
    dijkstra_search()
    astar_search()
    astar_end_to_end()

    for repetition in range(1, REPEATS + 1):

        # Alternate execution order to reduce order bias.
        if repetition % 2 == 1:
            order = [
                ("Dijkstra", dijkstra_search),
                ("A*_search", astar_search),
                ("A*_end_to_end", astar_end_to_end)
            ]
        else:
            order = [
                ("A*_end_to_end", astar_end_to_end),
                ("A*_search", astar_search),
                ("Dijkstra", dijkstra_search)
            ]

        for algorithm_name, function in order:

            result, elapsed_ms = measure_time(function)

            measurements.append({
                "repetition": repetition,
                "algorithm": algorithm_name,
                "execution_time_ms": elapsed_ms,
                "result": result
            })

    # Memory is measured separately from timing.
    memory_functions = [
        ("Dijkstra", dijkstra_search),
        ("A*_search", astar_search),
        ("A*_end_to_end", astar_end_to_end)
    ]

    memory_results = {}

    for algorithm_name, function in memory_functions:

        memory_values = []

        for _ in range(REPEATS):

            result, memory_kb = measure_peak_memory(function)

            memory_values.append(memory_kb)

        memory_results[algorithm_name] = statistics.median(
            memory_values
        )

    return measurements, preprocessing_median, memory_results


def create_summary(raw_results):
    """Calculate median and standard deviation."""

    grouped = defaultdict(list)

    for row in raw_results:

        key = (
            row["grid_size"],
            row["vertices"],
            row["directed_edges"],
            row["algorithm"]
        )

        grouped[key].append(row)

    summary = []

    for key, rows in grouped.items():

        times = [
            row["execution_time_ms"]
            for row in rows
        ]

        explored = [
            row["explored_vertices"]
            for row in rows
        ]

        pushes = [
            row["queue_pushes"]
            for row in rows
        ]

        pops = [
            row["queue_pops"]
            for row in rows
        ]

        memories = [
            row["median_peak_memory_kb"]
            for row in rows
        ]

        summary.append({
            "grid_size": key[0],
            "vertices": key[1],
            "directed_edges": key[2],
            "algorithm": key[3],
            "measurements": len(rows),
            "median_time_ms": round(
                statistics.median(times), 6
            ),
            "std_time_ms": round(
                statistics.stdev(times), 6
            ) if len(times) > 1 else 0,
            "median_explored_vertices": round(
                statistics.median(explored), 2
            ),
            "median_queue_pushes": round(
                statistics.median(pushes), 2
            ),
            "median_queue_pops": round(
                statistics.median(pops), 2
            ),
            "median_peak_memory_kb": round(
                statistics.median(memories), 2
            ),
            "correctness": "PASS"
        })

    return summary


def run_benchmarks():
    """Execute the complete experimental evaluation."""

    raw_results = []

    print("\n========== IMPROVED BENCHMARK ==========")

    total_networks = len(GRID_SIZES) * len(RANDOM_SEEDS)

    network_number = 0

    for size in GRID_SIZES:

        for seed in RANDOM_SEEDS:

            network_number += 1

            graph = generate_city(size, seed)

            start = "R0_C0"
            destination = f"R{size - 1}_C{size - 1}"

            vertices = len(graph.adjacency_list)

            edges = sum(
                len(neighbours)
                for neighbours in graph.adjacency_list.values()
            )

            print(
                f"\nNetwork {network_number}/{total_networks}"
                f" | Grid: {size}x{size}"
                f" | Seed: {seed}"
            )

            # Precompute A* heuristic scale.
            scale = calculate_heuristic_scale(graph)

            (
                measurements,
                preprocessing_time,
                memory_results
            ) = run_repeated_measurements(
                graph,
                start,
                destination,
                scale
            )

            # Get reference shortest-path cost.
            reference = dijkstra(
                graph,
                start,
                destination
            )["distance"]

            # Check all measured algorithm results.
            for measurement in measurements:

                result = measurement["result"]

                if result["distance"] != reference:
                    raise AssertionError(
                        f"Incorrect result: {measurement['algorithm']}, "
                        f"grid {size}, seed {seed}"
                    )

                algorithm_name = measurement["algorithm"]

                raw_results.append({
                    "grid_size": f"{size}x{size}",
                    "seed": seed,
                    "vertices": vertices,
                    "directed_edges": edges,
                    "repetition": measurement["repetition"],
                    "algorithm": algorithm_name,
                    "execution_time_ms": measurement[
                        "execution_time_ms"
                    ],
                    "preprocessing_time_ms": (
                        preprocessing_time
                        if algorithm_name == "A*_end_to_end"
                        else 0
                    ),
                    "median_peak_memory_kb": memory_results[
                        algorithm_name
                    ],
                    "explored_vertices": result[
                        "explored_vertices"
                    ],
                    "queue_pushes": result["queue_pushes"],
                    "queue_pops": result["queue_pops"],
                    "shortest_path_cost": result["distance"],
                    "correctness": "PASS"
                })

            print("Optimal route cost:", reference)
            print("Correctness: PASS")

    # Save raw measurements.
    with open(RAW_FILE, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=raw_results[0].keys()
        )

        writer.writeheader()
        writer.writerows(raw_results)

    # Calculate summary statistics.
    summary_results = create_summary(raw_results)

    with open(SUMMARY_FILE, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=summary_results[0].keys()
        )

        writer.writeheader()
        writer.writerows(summary_results)

    print("\n========== EXPERIMENT COMPLETE ==========")

    print("Networks tested:", total_networks)
    print("Seeds per grid size:", len(RANDOM_SEEDS))
    print("Repetitions:", REPEATS)
    print("Raw measurements:", len(raw_results))

    print("\nFiles generated:")
    print(RAW_FILE)
    print(SUMMARY_FILE)

    print("\nAll measured routes passed correctness checks.")


if __name__ == "__main__":
    run_benchmarks()
