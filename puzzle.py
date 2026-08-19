# ==========================================
# puzzle.py
# Handles reading and displaying the puzzle
# ==========================================

def read_puzzle():
    """Read the puzzle input from the user."""
    k = int(input("Enter puzzle size (3-5): "))

    board = []

    print(f"\nEnter {k * k} numbers (0 represents the empty space):")

    for _ in range(k * k):
        board.append(int(input()))

    return k, board


def display_board(k, board):
    """Display the puzzle in grid format."""

    print("\nCurrent Puzzle:\n")

    for i in range(k):
        for j in range(k):
            print(board[i * k + j], end=" ")
        print()