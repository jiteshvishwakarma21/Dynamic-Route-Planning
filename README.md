# Dynamic Route Planning for Emergency Vehicles

A Python-based route-planning system that uses Graphs, Dijkstra's Algorithm, A*, and Priority Queues to find efficient routes for emergency vehicles. The project also demonstrates how route recommendations can be recalculated when road travel times change.

## 1. Project Overview

Emergency vehicles such as ambulances and fire engines need efficient routes to reach their destinations. Road conditions and traffic can change, making an earlier route less suitable.

This project models a road network as a weighted graph and implements two shortest-path algorithms:

- **Dijkstra's Algorithm** – finds a shortest path using accumulated travel cost.
- **A* Search Algorithm** – uses accumulated travel cost and a heuristic estimate to guide the search.

The project also supports road-weight updates and recalculates a route from the vehicle's current location.

## 2. Objectives

- Represent locations and roads using a graph.
- Find shortest routes using Dijkstra's Algorithm.
- Implement A* Search with a heuristic.
- Use a priority queue to process promising locations.
- Update road travel times to represent changing traffic conditions.
- Compare algorithm performance through benchmarking.
- Test important cases such as disconnected roads and equal-cost routes.

## 3. Data Structures and Algorithms

| Concept | Purpose |
|---|---|
| Graph (Adjacency List) | Represents locations and connecting roads |
| Priority Queue | Selects the next location with the lowest estimated cost |
| Dijkstra's Algorithm | Calculates shortest paths using non-negative edge weights |
| A* Search | Uses a heuristic to guide shortest-path search |
| Euclidean Distance | Helps estimate remaining distance in A* |
| Dynamic Edge Updates | Changes road weights when traffic conditions change |

## 4. Project Structure

```text
Dynamic-Route-Planning/
│
├── main.py
├── graph.py
├── dijkstra.py
├── astar.py
├── traffic_updates.py
├── benchmark.py
├── test_cases.py
├── README.md
├── .gitignore
│
├── documentation/
│   └── algorithm_design.md
│
└── results/
    ├── benchmark_results.csv
    ├── benchmark_raw_results.csv
    ├── benchmark_summary.csv
    ├── phase9_experimental_analysis.xlsx
    │
    └── graphs/
        ├── execution_time.png
        ├── memory_comparison.png
        └── explored_vertices.png
```

## 5. Requirements

- Python 3.10 or later
- No external Python packages are required for the core implementation if it uses only Python's standard library.

## 6. How to Run

Clone the repository:

```bash
git clone https://github.com/jiteshvishwakarma21/Dynamic-Route-Planning.git
```

Move into the project directory:

```bash
cd Dynamic-Route-Planning
```

Run the main demonstration:

```bash
python main.py
```

## 7. Run Unit Tests

Execute:

```bash
python -m unittest test_cases -v
```

The test suite covers shortest routes, equal-cost routes, disconnected destinations, identical start and destination, traffic updates, blocked roads, invalid locations, and invalid road weights.

**Previously recorded test result:** 10 tests passed.

## 8. Run Benchmark Experiments

Execute:

```bash
python benchmark.py
```

The benchmark evaluates the algorithms on generated grid networks of different sizes.

The experiment uses:

- Four grid sizes: 10×10, 20×20, 30×30, and 40×40.
- Five random seeds per grid size.
- Eleven timing repetitions per network.
- Twenty generated networks in total.

Three timing tracks are compared:

1. Dijkstra.
2. A* search-only, with heuristic preprocessing excluded.
3. A* end-to-end, including heuristic preprocessing.

Benchmark outputs are stored in the `results/` directory.

## 9. Benchmark Results

All 660 recorded correctness observations passed.

The measured median execution times were:

| Grid size | Dijkstra (ms) | A* Search (ms) | A* End-to-end (ms) |
|---|---:|---:|---:|
| 10×10 | 0.0415 | 0.0508 | 0.0885 |
| 20×20 | 0.1844 | 0.2319 | 0.3880 |
| 30×30 | 0.4350 | 0.5448 | 0.8996 |
| 40×40 | 0.8231 | 1.0327 | 1.6652 |

### Observations

- Both algorithms returned optimal route costs in all tested benchmark observations.
- Dijkstra had lower median execution time in all four tested network sizes.
- A* explored marginally fewer vertices in some network sizes.
- A* heuristic preprocessing added computational overhead.
- In these experiments, the reduction in explored vertices did not compensate for that overhead.

**Interpretation:** Dijkstra was more efficient in the tested synthetic grid networks. This does not establish that Dijkstra is always faster than A*. Performance can vary with graph structure, heuristic quality, and implementation.

## 10. Benchmark Visualizations

### Execution Time

![Execution Time](results/graphs/execution_time.png)

### Memory Comparison

![Memory Comparison](results/graphs/memory_comparison.png)

### Explored Vertices

![Explored Vertices](results/graphs/explored_vertices.png)

## 11. Dynamic Traffic Updates

The project supports updating a road's travel-time weight.

When a traffic update is received:

1. The affected road weight is updated.
2. The ambulance's current location is used as the new starting point.
3. Dijkstra's Algorithm recalculates the route.
4. The updated route and travel cost are returned.

This demonstrates route recalculation after a road-condition change. It is a research/academic simulation, not a live traffic navigation system.

## 12. Limitations

- The benchmark uses generated grid networks rather than real city road data.
- The system does not connect to live traffic services.
- The project is a command-line academic implementation.
- Benchmark performance may differ on real road networks.
- Real emergency dispatch, road restrictions, and operational safety requirements are outside the current scope.

## 13. Future Improvements

- Integrate real road-network datasets.
- Add live traffic information.
- Explore more advanced route-planning algorithms.
- Develop a graphical map interface.
- Evaluate performance on larger and more varied road networks.

## 14. Author

**Jitesh Vishwakarma**

GitHub: [jiteshvishwakarma21](https://github.com/jiteshvishwakarma21)

Project repository: [Dynamic Route Planning](https://github.com/jiteshvishwakarma21/Dynamic-Route-Planning)

---

*Academic Data Structures and Algorithms project – Python implementation.*