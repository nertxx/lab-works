"""Вариант 11"""
import heapq
import math
def heuristic(node, goal, coordinates):
    x1, y1 = coordinates[node]
    x2, y2 = coordinates[goal]
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)
def find_alternative_paths(graph, coordinates, start, goal, k):
    priority_queue = []
    heapq.heappush(priority_queue, (heuristic(start, goal, coordinates), 0, start, [start]))
    found_paths = []
    while priority_queue and len(found_paths) < k:
        _, current_cost, current_node, path = heapq.heappop(priority_queue)
        if current_node == goal:
            found_paths.append((path, current_cost))
            continue
        for neighbor, edge_cost in graph[current_node]:
            if neighbor not in path:
                new_cost = current_cost + edge_cost
                new_path = path + [neighbor]
                new_f = new_cost + heuristic(neighbor, goal, coordinates)
                heapq.heappush(priority_queue, (new_f, new_cost, neighbor, new_path))
    return found_paths
graph = {
    "A": [("B", 2), ("C", 4), ("D", 7)],
    "B": [("A", 2), ("C", 1), ("E", 5)],
    "C": [("A", 4), ("B", 1), ("D", 2), ("E", 3)],
    "D": [("A", 7), ("C", 2), ("F", 3)],
    "E": [("B", 5), ("C", 3), ("F", 2)],
    "F": [("D", 3), ("E", 2)]
}
coordinates = {
    "A": (0, 0),
    "B": (2, 1),
    "C": (4, 1),
    "D": (5, 3),
    "E": (6, 0),
    "F": (8, 2)
}
start = "A"
goal = "F"
k = 5
paths = find_alternative_paths(graph, coordinates, start, goal, k)
for i, (path, cost) in enumerate(paths, start=1):
    print(f"{i}. {' -> '.join(path)} | стоимость: {cost}")