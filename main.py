# ==========================================
# Blockz Game - N Puzzle Solver
# ==========================================

import time

from puzzle import read_puzzle, display_board
from moves import move_blank
from solver import is_solved, solve
from generator import generate_puzzle


def play_game():
    print("===================================")
    print("      Welcome to Blockz Game")
    print("===================================")

    print("\n1. Generate Random Puzzle")
    print("2. Enter Puzzle Manually")
    print("3. Solve Puzzle using A*")
    print("4. Exit")

    option = input("\nChoose an option (1-4): ")

    if option == "1":
        k = int(input("\nEnter puzzle size (3-5): "))
        board = generate_puzzle(k)

    elif option == "2":
        k, board = read_puzzle()

    elif option == "3":
        k, board = read_puzzle()

        display_board(k, board)

        if board.count(0) != 1:
            print(
                "\nError: The puzzle must contain "
                "exactly one blank tile represented by 0."
            )
            return

        print("\nChecking puzzle solvability...")

        start_time = time.time()

        solution, states_explored = solve(board, k)

        elapsed = time.time() - start_time

        if not solution:
            print("\nNo solution found.")
            return

        print("\n===================================")
        print("        A* SOLUTION FOUND")
        print("===================================")

        print("Algorithm       : A*")
        print("Solution Moves  :", len(solution))
        print("States Explored :", states_explored)
        print(f"Time Taken      : {elapsed:.4f} seconds")

        print("\nSolution moves:")
        print(" -> ".join(solution))

        print("\nFinal Board:")

        solved_board = list(board)

        for move in solution:
            solved_board = move_blank(k, solved_board, move)

        display_board(k, solved_board)

        return

    elif option == "4":
        print("\nThank you for playing Blockz Game!")
        return "EXIT"

    else:
        print("\nInvalid option!")
        return

    display_board(k, board)

    if board.count(0) != 1:
        print(
            "\nError: The puzzle must contain "
            "exactly one blank tile represented by 0."
        )
        return

    start_time = time.time()
    moves_count = 0

    while True:

        elapsed = int(time.time() - start_time)

        minutes = elapsed // 60
        seconds = elapsed % 60

        print("\n==============================")
        print("        Blockz Game")
        print("==============================")

        print(f"Moves : {moves_count}")
        print(f"Time  : {minutes:02}:{seconds:02}")

        zero = board.index(0)

        row = zero // k
        col = zero % k

        print("\nBlank Tile Position")
        print("Row    :", row)
        print("Column :", col)

        if is_solved(board):

            print("\n🎉 Congratulations!")
            print("Puzzle Solved!")

            print("Total Moves :", moves_count)
            print(f"Time Taken  : {minutes:02}:{seconds:02}")

            break

        moves = []

        if row > 0:
            moves.append("UP")

        if row < k - 1:
            moves.append("DOWN")

        if col > 0:
            moves.append("LEFT")

        if col < k - 1:
            moves.append("RIGHT")

        print("\nPossible Moves:")
        print(", ".join(moves))

        choice = input(
            "\nChoose (UP/DOWN/LEFT/RIGHT) or QUIT: "
        ).upper()

        if choice == "QUIT":
            print("\nThanks for playing Blockz Game!")
            break

        old_board = board.copy()

        board = move_blank(k, board, choice)

        if board != old_board:
            moves_count += 1

        display_board(k, board)


def main():

    while True:

        result = play_game()

        if result == "EXIT":
            break

        print("\n==============================")
        print("1. Play Again")
        print("2. Exit")

        choice = input("\nChoose: ")

        if choice == "2":
            print("\nThank you for playing Blockz Game!")
            break


if __name__ == "__main__":
    main()