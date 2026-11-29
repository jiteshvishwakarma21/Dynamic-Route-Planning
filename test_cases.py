
import unittest

from graph import Graph
from dijkstra import dijkstra
from astar import astar


class TestRoutePlanning(unittest.TestCase):

    def create_basic_graph(self):
        """Create a sample road network."""

        graph = Graph()

        graph.add_road("Hospital", "A", 5)
        graph.add_road("Hospital", "B", 8)
        graph.add_road("A", "Emergency", 6)
        graph.add_road("B", "Emergency", 3)

        return graph

    def test_dijkstra_shortest_route(self):
        graph = self.create_basic_graph()

        result = dijkstra(graph, "Hospital", "Emergency")

        self.assertEqual(result["distance"], 11)
        self.assertEqual(result["route"][0], "Hospital")
        self.assertEqual(result["route"][-1], "Emergency")

    def test_astar_shortest_route(self):
        graph = self.create_basic_graph()

        result = astar(graph, "Hospital", "Emergency")

        self.assertEqual(result["distance"], 11)
        self.assertEqual(result["route"][0], "Hospital")
        self.assertEqual(result["route"][-1], "Emergency")

    def test_equal_cost_routes(self):
        graph = self.create_basic_graph()

        dijkstra_result = dijkstra(
            graph, "Hospital", "Emergency"
        )

        astar_result = astar(
            graph, "Hospital", "Emergency"
        )

        self.assertEqual(dijkstra_result["distance"], 11)
        self.assertEqual(astar_result["distance"], 11)

    def test_disconnected_destination(self):
        graph = Graph()

        graph.add_road("Hospital", "A", 5)
        graph.add_location("Emergency")

        dijkstra_result = dijkstra(
            graph, "Hospital", "Emergency"
        )

        astar_result = astar(
            graph, "Hospital", "Emergency"
        )

        self.assertIsNone(dijkstra_result["route"])
        self.assertIsNone(astar_result["route"])

    def test_same_start_and_destination(self):
        graph = self.create_basic_graph()

        dijkstra_result = dijkstra(
            graph, "Hospital", "Hospital"
        )

        astar_result = astar(
            graph, "Hospital", "Hospital"
        )

        self.assertEqual(dijkstra_result["route"], ["Hospital"])
        self.assertEqual(dijkstra_result["distance"], 0)

        self.assertEqual(astar_result["route"], ["Hospital"])
        self.assertEqual(astar_result["distance"], 0)

    def test_traffic_update(self):
        graph = self.create_basic_graph()

        graph.update_road("A", "Emergency", 15)

        dijkstra_result = dijkstra(
            graph, "Hospital", "Emergency"
        )

        astar_result = astar(
            graph, "Hospital", "Emergency"
        )

        self.assertEqual(dijkstra_result["distance"], 11)
        self.assertEqual(astar_result["distance"], 11)

        self.assertIn("B", dijkstra_result["route"])

    def test_blocked_road(self):
        graph = self.create_basic_graph()

        graph.remove_road("Hospital", "B")

        result = dijkstra(
            graph, "Hospital", "Emergency"
        )

        self.assertEqual(result["distance"], 11)
        self.assertNotIn("B", result["route"])

    def test_algorithms_return_same_cost(self):
        graph = self.create_basic_graph()

        dijkstra_result = dijkstra(
            graph, "Hospital", "Emergency"
        )

        astar_result = astar(
            graph, "Hospital", "Emergency"
        )

        self.assertEqual(
            dijkstra_result["distance"],
            astar_result["distance"]
        )

    def test_invalid_start_location(self):
        graph = self.create_basic_graph()

        with self.assertRaises(ValueError):
            dijkstra(graph, "Unknown", "Emergency")

    def test_invalid_road_weight(self):
        graph = Graph()

        with self.assertRaises(ValueError):
            graph.add_road("A", "B", -5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
