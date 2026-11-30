
import json
from pathlib import Path

from algorithms.graph import Graph


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"


def load_json(filename):
    file_path = DATA_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_delivery_data():
    locations_data = load_json("locations.json")
    roads_data = load_json("roads.json")
    deliveries_data = load_json("deliveries.json")

    graph = Graph()

    for location in locations_data["locations"]:
        graph.add_location(
            location["id"],
            location["name"]
        )

    for road in roads_data["roads"]:
        graph.add_road(
            road["from"],
            road["to"],
            road["distance"]
        )

    deliveries = deliveries_data["deliveries"]

    return graph, deliveries
