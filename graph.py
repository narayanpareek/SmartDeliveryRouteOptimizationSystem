
class Graph:
    def __init__(self):
        self.adjacency_list = {}
        self.locations = {}

    def add_location(self, location_id, name):
        if location_id not in self.adjacency_list:
            self.adjacency_list[location_id] = []
            self.locations[location_id] = name

    def add_road(self, location1, location2, distance):
        if location1 not in self.adjacency_list:
            raise ValueError(f"Location {location1} does not exist")

        if location2 not in self.adjacency_list:
            raise ValueError(f"Location {location2} does not exist")

        if distance <= 0:
            raise ValueError("Road distance must be positive")

        self.adjacency_list[location1].append((location2, distance))
        self.adjacency_list[location2].append((location1, distance))

    def get_neighbors(self, location):
        return self.adjacency_list.get(location, [])

    def display_graph(self):
        print("\nDELIVERY ROAD NETWORK")
        print("---------------------")

        for location, neighbors in self.adjacency_list.items():
            print(f"{location} ({self.locations[location]})")

            for neighbor, distance in neighbors:
                print(f"  -> {neighbor}: {distance} km")

    def get_location_name(self, location_id):
        return self.locations.get(location_id, "Unknown Location")
