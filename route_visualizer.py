
import matplotlib.pyplot as plt


def visualize_graph(graph, shortest_path=None):
    positions = {
        "A": (1, 5),
        "B": (3, 6),
        "C": (3, 4),
        "D": (5, 6),
        "E": (6, 4),
        "F": (7, 6),
        "G": (8, 4),
        "H": (9, 6),
        "I": (10, 4),
        "J": (11, 6)
    }

    shortest_path = shortest_path or []
    path_edges = set()

    for i in range(len(shortest_path) - 1):
        edge = frozenset(
            (shortest_path[i], shortest_path[i + 1])
        )
        path_edges.add(edge)

    plt.figure(figsize=(13, 7))

    # Draw all roads
    for location, neighbors in graph.adjacency_list.items():
        x1, y1 = positions[location]

        for neighbor, distance in neighbors:
            x2, y2 = positions[neighbor]

            plt.plot(
                [x1, x2],
                [y1, y2],
                color="gray",
                linewidth=1.5,
                zorder=1
            )

            middle_x = (x1 + x2) / 2
            middle_y = (y1 + y2) / 2

            plt.text(
                middle_x,
                middle_y + 0.12,
                str(distance),
                fontsize=8,
                color="black"
            )

    # Highlight the shortest route
    for i in range(len(shortest_path) - 1):
        first = shortest_path[i]
        second = shortest_path[i + 1]

        x_values = [positions[first][0], positions[second][0]]
        y_values = [positions[first][1], positions[second][1]]

        plt.plot(
            x_values,
            y_values,
            color="red",
            linewidth=3,
            zorder=2
        )

    # Draw delivery locations
    for location, (x, y) in positions.items():
        plt.scatter(
            x,
            y,
            s=450,
            color="skyblue",
            edgecolors="black",
            zorder=3
        )

        name = graph.get_location_name(location)

        plt.text(
            x,
            y,
            location,
            ha="center",
            va="center",
            fontsize=10,
            fontweight="bold",
            zorder=4
        )

        plt.text(
            x,
            y - 0.45,
            name,
            ha="center",
            fontsize=8
        )

    plt.title(
        "Smart Delivery Route Optimization System",
        fontsize=15
    )

    plt.xlabel("Location X")
    plt.ylabel("Location Y")
    plt.grid(True, linestyle="--", alpha=0.4)
    plt.tight_layout()

    plt.show()
