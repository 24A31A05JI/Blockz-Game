# ==========================================
# moves.py
# Handles all blank tile movements
# ==========================================

def move_blank(k, board, direction):
    """Move the blank tile in the given direction."""

    zero = board.index(0)

    row = zero // k
    col = zero % k

    if direction == "UP" and row > 0:
        swap = zero - k

    elif direction == "DOWN" and row < k - 1:
        swap = zero + k

    elif direction == "LEFT" and col > 0:
        swap = zero - 1

    elif direction == "RIGHT" and col < k - 1:
        swap = zero + 1

    else:
        print("\nInvalid Move!")
        return board

    # Swap the blank tile with the selected tile
    board[zero], board[swap] = board[swap], board[zero]

    return board