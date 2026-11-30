import heapq


def heuristic(state, goal):
    distance = 0
    goal_positions = {value: index for index, value in enumerate(goal)}
    for index, value in enumerate(state):
        if value != 0:
            target = goal_positions[value]
            distance += abs(index // 3 - target // 3) + abs(index % 3 - target % 3)
    return distance


def neighbors(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)
    moves = []
    for dr, dc, name in [(-1, 0, "Up"), (1, 0, "Down"), (0, -1, "Left"), (0, 1, "Right")]:
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            target = nr * 3 + nc
            next_state = list(state)
            next_state[zero], next_state[target] = next_state[target], next_state[zero]
            moves.append((tuple(next_state), name))
    return moves


def solve(start, goal):
    queue = [(heuristic(start, goal), 0, start, [])]
    best_cost = {start: 0}
    while queue:
        _, cost, state, path = heapq.heappop(queue)
        if state == goal:
            return path
        if cost != best_cost[state]:
            continue
        for next_state, move in neighbors(state):
            new_cost = cost + 1
            if new_cost < best_cost.get(next_state, float("inf")):
                best_cost[next_state] = new_cost
                heapq.heappush(queue, (new_cost + heuristic(next_state, goal), new_cost, next_state, path + [(next_state, move)]))
    return None


def main():
    start = tuple(map(int, input("Enter 9 numbers (use 0 for blank): ").split()))
    goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
    if len(start) != 9 or set(start) != set(range(9)):
        print("Invalid puzzle.")
        return
    solution = solve(start, goal)
    if solution is None:
        print("No solution found.")
        return
    print("Number of moves:", len(solution))
    for state, move in solution:
        print(move)
        for i in range(0, 9, 3):
            print(state[i:i + 3])


if __name__ == "__main__":
    main()
