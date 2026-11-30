
from data_loader import load_delivery_data
from algorithms.dijkstra import dijkstra, get_shortest_path
from algorithms.scheduler import (
    schedule_deliveries,
    display_schedule,
    verify_schedule
)
from visualization.route_visualizer import visualize_graph
from performance import calculate_performance
from delivery_search import search_delivery, display_delivery
from delivery_validator import validate_deliveries


def main():
    print("=" * 55)
    print("       SMART DELIVERY ROUTE OPTIMIZATION SYSTEM")
    print("=" * 55)

    graph, deliveries = load_delivery_data()

    print("\nVALIDATING DELIVERY DATA")
    if not validate_deliveries(deliveries, graph):
        print("System stopped due to invalid delivery data.")
        return

    graph.display_graph()

    start = "A"
    destination = "D"

    distances, previous = dijkstra(graph, start)

    shortest_path = get_shortest_path(
        previous,
        start,
        destination
    )

    print("\nSHORTEST DELIVERY ROUTE")
    print("-----------------------")
    print("Starting Location:", graph.get_location_name(start))
    print("Destination:", graph.get_location_name(destination))

    if shortest_path:
        route_names = [
            graph.get_location_name(location)
            for location in shortest_path
        ]

        print("Route:", " -> ".join(route_names))
        print("Route IDs:", " -> ".join(shortest_path))
        print("Total Distance:", distances[destination], "km")
    else:
        print("No route available.")

    scheduled = schedule_deliveries(deliveries)
    display_schedule(scheduled)

    verify_schedule(deliveries, scheduled)

    calculate_performance(
        graph,
        deliveries,
        shortest_path,
        distances,
        destination
    )

    print("\nDELIVERY SEARCH")
    print("---------------")

    result = search_delivery(deliveries, 104)
    display_delivery(result)

    print("\nOpening route visualization...")
    visualize_graph(graph, shortest_path)

    print("\nSYSTEM EXECUTION COMPLETED")
    print("=" * 55)


if __name__ == "__main__":
    main()
