
import time

from data_loader import load_delivery_data
from algorithms.dijkstra import dijkstra


def analyze_performance():
    graph, deliveries = load_delivery_data()

    start_location = "A"

    start_time = time.perf_counter()

    distances, previous = dijkstra(
        graph,
        start_location
    )

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    total_locations = len(graph.adjacency_list)

    total_roads = sum(
        len(neighbors)
        for neighbors in graph.adjacency_list.values()
    ) // 2

    print("\nALGORITHM PERFORMANCE ANALYSIS")
    print("--------------------------------")
    print("Algorithm: Dijkstra's Shortest Path")
    print("Starting Location:", start_location)
    print("Total Locations:", total_locations)
    print("Total Roads:", total_roads)
    print("Execution Time:", execution_time, "seconds")
    print("Calculated Routes:", len(distances))

    print("\nDISTANCES FROM WAREHOUSE")

    for location, distance in distances.items():
        print(location, ":", distance, "km")


if __name__ == "__main__":
    analyze_performance()
