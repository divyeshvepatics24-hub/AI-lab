def alpha_beta(depth, node, maximizing, values, alpha, beta, max_depth):
    if depth == max_depth:
        return values[node]
    if maximizing:
        best = -float("inf")
        for child in range(2):
            value = alpha_beta(depth + 1, node * 2 + child, False, values, alpha, beta, max_depth)
            best = max(best, value)
            alpha = max(alpha, best)
            if beta <= alpha:
                break
        return best
    best = float("inf")
    for child in range(2):
        value = alpha_beta(depth + 1, node * 2 + child, True, values, alpha, beta, max_depth)
        best = min(best, value)
        beta = min(beta, best)
        if beta <= alpha:
            break
    return best


def main():
    depth = int(input("Enter depth of binary game tree: "))
    leaf_count = 2 ** depth
    values = [int(value) for value in input(f"Enter {leaf_count} leaf values: ").split()]
    if len(values) != leaf_count:
        print("Incorrect number of values.")
        return
    result = alpha_beta(0, 0, True, values, -float("inf"), float("inf"), depth)
    print("Optimal value:", result)


if __name__ == "__main__":
    main()
