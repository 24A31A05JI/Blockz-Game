from astar import solve_puzzle as astar_solve


def is_solved(board):
    """
    Check whether the puzzle is solved with blank (0) at the end.
    """
    k_sq = len(board)
    goal = list(range(1, k_sq)) + [0]
    return board == goal


def solve(start_board, k):
    """
    Solve the puzzle using A* / IDA* Search.
    """
    return astar_solve(start_board, k)