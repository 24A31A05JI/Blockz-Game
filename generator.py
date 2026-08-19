# ==========================================
# generator.py
# Generates random solvable puzzle boards
# ==========================================

import random


def is_solvable(board, k):
    """
    Check whether the puzzle is solvable.
    """

    values = [x for x in board if x != 0]

    inversions = 0

    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            if values[i] > values[j]:
                inversions += 1

    # Odd-sized board
    if k % 2 == 1:
        return inversions % 2 == 0

    # Even-sized board
    blank_index = board.index(0)

    blank_row_from_bottom = k - (blank_index // k)

    if blank_row_from_bottom % 2 == 0:
        return inversions % 2 == 1
    else:
        return inversions % 2 == 0


def generate_puzzle(k):
    """
    Generate a random solvable puzzle.
    """

    while True:

        board = list(range(k * k))

        random.shuffle(board)

        if is_solvable(board, k):
            return board