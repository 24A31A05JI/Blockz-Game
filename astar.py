# ==========================================
# astar.py
# Optimized A* / Weighted A* Search Algorithm
# ==========================================

import heapq


# ==========================================
# HEURISTIC: MANHATTAN DISTANCE + LINEAR CONFLICT
# ==========================================

def manhattan_distance_with_linear_conflict(board, k):
    distance = 0

    # 1. Standard Manhattan Distance
    for index, tile in enumerate(board):
        if tile == 0:
            continue

        goal_row = (tile - 1) // k
        goal_col = (tile - 1) % k

        row = index // k
        col = index % k

        distance += abs(goal_row - row) + abs(goal_col - col)

    # 2. Row Linear Conflicts
    for r in range(k):
        max_val = -1
        for c in range(k):
            tile = board[r * k + c]
            if tile != 0 and (tile - 1) // k == r:
                if tile < max_val:
                    distance += 2
                else:
                    max_val = tile

    # 3. Column Linear Conflicts
    for c in range(k):
        max_val = -1
        for r in range(k):
            tile = board[r * k + c]
            if tile != 0 and (tile - 1) % k == c:
                if tile < max_val:
                    distance += 2
                else:
                    max_val = tile

    return distance


# ==========================================
# GET NEIGHBOURS
# ==========================================

def get_neighbors(board, k):
    neighbors = []

    zero = board.index(0)

    row = zero // k
    col = zero % k

    directions = [
        (-1, 0, "UP"),
        (1, 0, "DOWN"),
        (0, -1, "LEFT"),
        (0, 1, "RIGHT")
    ]

    for dr, dc, move in directions:
        nr = row + dr
        nc = col + dc

        if 0 <= nr < k and 0 <= nc < k:
            swap = nr * k + nc

            new_board = list(board)

            new_board[zero], new_board[swap] = (
                new_board[swap],
                new_board[zero]
            )

            neighbors.append((tuple(new_board), move))

    return neighbors


# ==========================================
# SOLVABILITY CHECK
# ==========================================

def is_solvable(board, k):
    inversions = 0

    arr = [x for x in board if x != 0]

    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] > arr[j]:
                inversions += 1

    if k % 2 == 1:
        return inversions % 2 == 0

    blank_row_from_bottom = k - (board.index(0) // k)

    if blank_row_from_bottom % 2 == 0:
        return inversions % 2 == 1
    else:
        return inversions % 2 == 0


# ==========================================
# UNIVERSAL A* SOLVER (Supports 3x3, 4x4, 5x5)
# ==========================================

def solve_puzzle(start_board, k):
    if not is_solvable(start_board, k):
        return [], 0

    goal = tuple(list(range(1, k * k)) + [0])
    start = tuple(start_board)

    if start == goal:
        return [], 0

    # Weight factor to speed up search on larger boards
    # k=3: Standard A* (w=1.0)
    # k=4: Weighted A* (w=1.5)
    # k=5: Weighted A* (w=2.0)
    weight = 1.0 if k == 3 else (1.5 if k == 4 else 2.0)

    priority_queue = []
    
    start_h = manhattan_distance_with_linear_conflict(start, k)
    
    # Priority queue stores: (f_score, g_score, state)
    heapq.heappush(
        priority_queue,
        (
            start_h * weight,
            0,
            start
        )
    )

    visited = set()
    parent = {}
    move_taken = {}
    g_score = {start: 0}

    states_explored = 0
    MAX_STATES = 200000

    while priority_queue:
        _, current_cost, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)
        states_explored += 1

        if states_explored >= MAX_STATES:
            break

        if current == goal:
            path = []
            state = current

            while state != start:
                path.append(move_taken[state])
                state = parent[state]

            path.reverse()
            return path, states_explored

        for neighbor, move in get_neighbors(current, k):
            if neighbor in visited:
                continue

            new_cost = current_cost + 1

            if neighbor not in g_score or new_cost < g_score[neighbor]:
                g_score[neighbor] = new_cost
                parent[neighbor] = current
                move_taken[neighbor] = move

                h = manhattan_distance_with_linear_conflict(neighbor, k)
                
                # f(n) = g(n) + w * h(n)
                f_score = new_cost + (weight * h)

                heapq.heappush(
                    priority_queue,
                    (
                        f_score,
                        new_cost,
                        neighbor
                    )
                )

    return [], states_explored