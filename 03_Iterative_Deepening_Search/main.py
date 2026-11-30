def depth_limited_search(graph, node, goal, limit, path):
    if node == goal:
        return path + [node]
    if limit == 0:
        return None
    for neighbor in graph.get(node, []):
        if neighbor not in path:
            result = depth_limited_search(graph, neighbor, goal, limit - 1, path + [node])
            if result is not None:
                return result
    return None


def iterative_deepening_search(graph, start, goal, max_depth):
    for depth in range(max_depth + 1):
        result = depth_limited_search(graph, start, goal, depth, [])
        if result is not None:
            return result, depth
    return None, None


def main():
    graph = {}
    count = int(input("Number of edges: "))
    for _ in range(count):
        source, destination = input("Enter edge (from to): ").split()
        graph.setdefault(source, []).append(destination)
        graph.setdefault(destination, [])
    start = input("Start node: ")
    goal = input("Goal node: ")
    max_depth = int(input("Maximum depth: "))
    path, depth = iterative_deepening_search(graph, start, goal, max_depth)
    print("Path:", " -> ".join(path) if path else "Not found")
    if path:
        print("Depth:", depth)


if __name__ == "__main__":
    main()
