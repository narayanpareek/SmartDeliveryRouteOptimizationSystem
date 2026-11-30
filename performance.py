
def calculate_performance(graph, deliveries, shortest_path, distances, destination):
    total_locations = len(graph.adjacency_list)

    total_roads = sum(
        len(neighbors)
        for neighbors in graph.adjacency_list.values()
    ) // 2

    total_deliveries = len(deliveries)

    shortest_distance = distances.get(destination, float("inf"))

    route_locations = len(shortest_path)

    print("\nDELIVERY SYSTEM PERFORMANCE METRICS")
    print("-----------------------------------")
    print("Total Locations:", total_locations)
    print("Total Roads:", total_roads)
    print("Total Deliveries:", total_deliveries)

    if shortest_distance == float("inf"):
        print("Shortest Route Distance: No route available")
    else:
        print("Shortest Route Distance:", shortest_distance, "km")

    print("Locations in Shortest Route:", route_locations)
