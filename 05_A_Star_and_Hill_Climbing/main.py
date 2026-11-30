import heapq
import random


def a_star(graph, heuristic, start, goal):
    queue = [(heuristic.get(start, 0), 0, start, [start])]
    best_cost = {start: 0}
    while queue:
        _, cost, node, path = heapq.heappop(queue)
        if node == goal:
            return path, cost
        if cost != best_cost[node]:
            continue
        for neighbor, edge_cost in graph.get(node, []):
            new_cost = cost + edge_cost
            if new_cost < best_cost.get(neighbor, float("inf")):
                best_cost[neighbor] = new_cost
                priority = new_cost + heuristic.get(neighbor, 0)
                heapq.heappush(queue, (priority, new_cost, neighbor, path + [neighbor]))
    return None, float("inf")


def hill_climbing(function, start, step=0.1, iterations=1000):
    current = start
    for _ in range(iterations):
        candidates = [current - step, current + step]
        next_value = max(candidates, key=function)
        if function(next_value) <= function(current):
            break
        current = next_value
    return current, function(current)


def main():
    graph = {}
    heuristic = {}
    edge_count = int(input("Number of edges for A*: "))
    for _ in range(edge_count):
        source, destination, cost = input("Enter edge (from to cost): ").split()
        graph.setdefault(source, []).append((destination, float(cost)))
        graph.setdefault(destination, [])
    for node in graph:
        heuristic[node] = float(input(f"Heuristic for {node}: "))
    start = input("A* start: ")
    goal = input("A* goal: ")
    path, cost = a_star(graph, heuristic, start, goal)
    print("A* path:", path)
    print("A* cost:", cost)
    function = lambda x: -(x - 3) ** 2 + 9
    point, value = hill_climbing(function, random.uniform(-5, 10))
    print("Hill climbing maximum:", point)
    print("Function value:", value)


if __name__ == "__main__":
    main()
