
# Smart Delivery Route Optimization System

## MCA Capstone Project

**Programming Language:** Python 3  
**Project Type:** Data Structures and Algorithms  
**Interface:** Console Application

## 1. Project Overview

The Smart Delivery Route Optimization System is designed to calculate shortest delivery routes and organize delivery schedules.

It uses graph data structures, Dijkstra's shortest path algorithm, Min Heap and Greedy Scheduling to improve delivery planning.

## 2. Project Objectives

- Represent delivery locations and roads using a graph.
- Calculate shortest routes between locations.
- Schedule deliveries according to priority and deadlines.
- Search for delivery records.
- Validate delivery information.
- Visualize the delivery road network.
- Analyze algorithm performance.

## 3. Technologies Used

- Python 3
- PyCharm
- JSON
- Matplotlib
- Python unittest framework

## 4. Data Structures

- Graph using an adjacency list
- Custom Min Heap
- Dictionary
- List

## 5. Algorithms

- Dijkstra's Shortest Path Algorithm
- Greedy Delivery Scheduling
- Linear Search
- Heap operations

## 6. Project Structure

```text
SmartDeliveryRouteOptimization/
│
├── algorithms/
│   ├── __init__.py
│   ├── graph.py
│   ├── dijkstra.py
│   ├── min_heap.py
│   └── scheduler.py
│
├── data/
│   ├── locations.json
│   ├── roads.json
│   └── deliveries.json
│
├── visualization/
│   ├── __init__.py
│   └── route_visualizer.py
│
├── tests/
│   ├── __init__.py
│   └── test_routes.py
│
├── reports/
│   └── performance_report.txt
│
├── docs/
│   ├── phase1_design.md
│   ├── phase3_complexity_analysis.md
│   ├── phase4_testing_report.md
│   └── phase5_results.md
│
├── data_loader.py
├── performance.py
├── delivery_search.py
├── delivery_validator.py
├── performance_analysis.py
├── main.py
└── README.md
```

## 7. Installation

Install Python 3.

Install Matplotlib using:

```bash
python -m pip install matplotlib
```

## 8. How to Run

Open the project folder in PyCharm.

Run the main application:

```bash
python main.py
```

Run unit tests:

```bash
python -m unittest tests.test_routes -v
```

Run performance analysis:

```bash
python performance_analysis.py
```

## 9. Sample Results

### Shortest Route to Airport

Starting Location: Warehouse (A)

Destination: Airport (D)

Route: A -> C -> B -> D

Total Distance: 8 km

### Alternative Route to Residential Area

Route: A -> C -> B -> H -> I -> J

Total Distance: 19 km

## 10. Testing

The application includes 18 unit tests covering:

- Graph creation
- Road connections
- Shortest-path calculation
- Delivery scheduling
- Delivery search
- Invalid delivery data
- Deadline validation
- Duplicate delivery IDs
- Disconnected locations
- Invalid road connections

All 18 tests passed in the recorded test run.

## 11. Performance Complexity

| Algorithm | Time Complexity |
|---|---|
| Graph insertion | O(1) average |
| Min Heap insertion | O(log V) |
| Min Heap deletion | O(log V) |
| Dijkstra's Algorithm | O((V + E) log V) |
| Greedy Scheduling | O(D log D) |
| Linear Search | O(D) |

## 12. Future Enhancements

- Real-time GPS tracking
- Traffic-aware route optimization
- Graphical user interface
- Driver and vehicle management
- Database integration
- Mobile application

## 13. Conclusion

This project demonstrates the practical implementation of data structures and algorithms in delivery route optimization.

It calculates shortest routes, schedules deliveries, validates records and displays the delivery network through visualization.
