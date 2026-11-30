
import unittest

from algorithms.graph import Graph
from algorithms.dijkstra import dijkstra, get_shortest_path
from algorithms.scheduler import schedule_deliveries, verify_schedule
from delivery_search import search_delivery
from delivery_validator import validate_deliveries


class TestDeliverySystem(unittest.TestCase):

    def setUp(self):
        self.graph = Graph()
        self.graph.add_location("A", "Warehouse")
        self.graph.add_location("B", "City Center")
        self.graph.add_location("C", "Railway Station")
        self.graph.add_location("D", "Airport")

        self.graph.add_road("A", "B", 4)
        self.graph.add_road("A", "C", 2)
        self.graph.add_road("B", "C", 1)
        self.graph.add_road("B", "D", 5)

        self.deliveries = [
            {"id": 101, "location": "B", "priority": 3, "deadline": "10:00"},
            {"id": 102, "location": "C", "priority": 1, "deadline": "12:00"},
            {"id": 103, "location": "D", "priority": 2, "deadline": "11:00"}
        ]

    def test_graph_creation(self):
        self.assertEqual(len(self.graph.adjacency_list), 4)

    def test_road_connection(self):
        self.assertIn(("B", 4), self.graph.get_neighbors("A"))

    def test_dijkstra_distance(self):
        distances, previous = dijkstra(self.graph, "A")
        self.assertEqual(distances["D"], 8)

    def test_shortest_path(self):
        distances, previous = dijkstra(self.graph, "A")
        path = get_shortest_path(previous, "A", "D")
        self.assertEqual(path, ["A", "C", "B", "D"])

    def test_delivery_scheduling(self):
        scheduled = schedule_deliveries(self.deliveries)
        self.assertEqual(scheduled[0]["id"], 101)

    def test_delivery_search(self):
        result = search_delivery(self.deliveries, 102)
        self.assertEqual(result["location"], "C")

    def test_invalid_delivery_search(self):
        result = search_delivery(self.deliveries, 999)
        self.assertIsNone(result)

    def test_delivery_validation(self):
        self.assertTrue(validate_deliveries(self.deliveries, self.graph))

    def test_invalid_road_distance(self):
        with self.assertRaises(ValueError):
            self.graph.add_road("A", "D", 0)

    def test_invalid_start_location(self):
        with self.assertRaises(ValueError):
            dijkstra(self.graph, "Z")

    def test_disconnected_location(self):
        self.graph.add_location("E", "Remote Area")
        distances, previous = dijkstra(self.graph, "A")
        self.assertEqual(distances["E"], float("inf"))

    def test_schedule_verification(self):
        scheduled = schedule_deliveries(self.deliveries)
        self.assertTrue(verify_schedule(self.deliveries, scheduled))

    def test_invalid_delivery_location(self):
        invalid = [
            {"id": 104, "location": "Z", "priority": 3, "deadline": "10:00"}
        ]
        self.assertFalse(validate_deliveries(invalid, self.graph))

    def test_invalid_delivery_priority(self):
        invalid = [
            {"id": 105, "location": "A", "priority": 5, "deadline": "10:00"}
        ]
        self.assertFalse(validate_deliveries(invalid, self.graph))

    def test_valid_deadline(self):
        valid = [
            {"id": 106, "location": "A", "priority": 2, "deadline": "09:30"}
        ]
        self.assertTrue(validate_deliveries(valid, self.graph))

    def test_invalid_deadline(self):
        invalid = [
            {"id": 107, "location": "A", "priority": 2, "deadline": "25:70"}
        ]
        self.assertFalse(validate_deliveries(invalid, self.graph))

    def test_duplicate_delivery_ids(self):
        invalid = [
            {"id": 108, "location": "A", "priority": 2, "deadline": "10:00"},
            {"id": 108, "location": "B", "priority": 1, "deadline": "11:00"}
        ]
        self.assertFalse(validate_deliveries(invalid, self.graph))

    def test_road_with_unknown_location(self):
        with self.assertRaises(ValueError):
            self.graph.add_road("A", "Z", 5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
