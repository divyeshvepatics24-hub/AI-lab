def print_board(board):
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i + 3]))
        if i < 6:
            print("--+---+--")


def winner(board):
    lines = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
    for a, b, c in lines:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    return None


def minimax(board, maximizing):
    result = winner(board)
    if result == "X":
        return 1
    if result == "O":
        return -1
    if " " not in board:
        return 0
    scores = []
    mark = "X" if maximizing else "O"
    for i in range(9):
        if board[i] == " ":
            board[i] = mark
            scores.append(minimax(board, not maximizing))
            board[i] = " "
    return max(scores) if maximizing else min(scores)


def computer_move(board):
    best_score = -float("inf")
    best_move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                best_move = i
    return best_move


def main():
    board = [" "] * 9
    print("You are O. Computer is X.")
    while True:
        move = computer_move(board)
        if move is not None:
            board[move] = "X"
        print_board(board)
        if winner(board) or " " not in board:
            break
        try:
            position = int(input("Enter your position (1-9): ")) - 1
        except ValueError:
            print("Enter a number from 1 to 9.")
            continue
        if position < 0 or position > 8 or board[position] != " ":
            print("Invalid position.")
            continue
        board[position] = "O"
        print_board(board)
        if winner(board) or " " not in board:
            break
    result = winner(board)
    print("Computer wins." if result == "X" else "You win." if result == "O" else "Draw.")


if __name__ == "__main__":
    main()
