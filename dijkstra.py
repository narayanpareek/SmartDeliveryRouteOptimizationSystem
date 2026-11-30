
from algorithms.min_heap import MinHeap


def dijkstra(graph, start):
    if start not in graph.adjacency_list:
        raise ValueError(f"Starting location {start} does not exist")

    distances = {
        location: float("inf")
        for location in graph.adjacency_list
    }

    previous = {
        location: None
        for location in graph.adjacency_list
    }

    distances[start] = 0

    min_heap = MinHeap()
    min_heap.push((0, start))

    while not min_heap.is_empty():
        current_distance, current_location = min_heap.pop()

        if current_distance > distances[current_location]:
            continue

        for neighbor, road_distance in graph.get_neighbors(current_location):
            new_distance = current_distance + road_distance

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_location

                min_heap.push((new_distance, neighbor))

    return distances, previous


def get_shortest_path(previous, start, destination):
    if destination not in previous:
        return []

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    if not path or path[0] != start:
        return []

    return path
