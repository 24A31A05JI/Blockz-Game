# ==========================================
# gui.py
# Blockz Game - Professional GUI
# ==========================================

import tkinter as tk
from tkinter import messagebox
import time
import random
import threading

from astar import solve_puzzle, is_solvable


class BlockzGUI:

    def __init__(self, root):

        self.root = root

        self.root.title("BLOCKZ GAME - SlideSolver")

        self.root.geometry("850x850")

        self.root.resizable(False, False)

        self.root.configure(bg="#F4F6F9")

        self.k = 3

        self.board = [
            1, 2, 3,
            4, 5, 6,
            0, 7, 8
        ]

        self.moves_count = 0

        self.start_time = None

        self.timer_running = False

        self.create_menu()
  
        self.create_interface()

        self.create_board()


    # ==========================================
    # MAIN INTERFACE
    # ==========================================
    def create_menu(self):

        menubar = tk.Menu(self.root)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Random Puzzle", command=self.random_puzzle)
        file_menu.add_command(label="Reset", command=self.reset_puzzle)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)

        menubar.add_cascade(label="File", menu=file_menu)

        game_menu = tk.Menu(menubar, tearoff=0)
        game_menu.add_command(label="Solve using A*", command=self.solve_puzzle)

        menubar.add_cascade(label="Game", menu=game_menu)

        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Instructions", command=self.show_instructions)
        help_menu.add_command(label="About", command=self.show_about)

        menubar.add_cascade(label="Help", menu=help_menu)

        self.root.config(menu=menubar)

    def create_interface(self):

        # Header
        header = tk.Frame(
            self.root,
            bg="#1f2937",
            height=120
        )

        header.pack(
            fill="x"
        )

        title = tk.Label(
            header,
            text="🧩 BLOCKZ GAME",
            font=("Segoe UI", 32, "bold"),
            fg="white",
            bg="#1F2937",
            pady=10
        )

        title.pack(
            pady=(20, 2)
        )

        subtitle = tk.Label(
            header,
            text="N-Puzzle Solver • A* Search Algorithm",
            font=("Arial", 13),
            fg="#d1d5db",
            bg="#1f2937"
        )

        subtitle.pack()


        # Main content
        content = tk.Frame(
            self.root
        )

        content.pack(
            fill="both",
            expand=True,
            padx=40,
            pady=25
        )


        # Puzzle size
        settings = tk.Frame(
            content
        )

        settings.pack(
            pady=10
        )

        tk.Label(
            settings,
            text="Puzzle Size:",
            font=("Arial", 13, "bold")
        ).pack(
            side="left",
            padx=8
        )


        self.size_var = tk.StringVar(
            value="3"
        )


        size_menu = tk.OptionMenu(
            settings,
            self.size_var,
            "3",
            "4",
            "5",
            command=self.change_size
        )

        size_menu.config(
            font=("Arial", 12),
            width=5
        )

        size_menu.pack(
            side="left"
        )


        # Board
        self.board_frame = tk.Frame(
            content
        )

        self.board_frame.pack(
            pady=20
        )


        # Statistics
        stats_frame = tk.LabelFrame(
            content,
            text=" Game Statistics ",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10
        )

        stats_frame.pack(
            fill="x",
            pady=10
        )


        self.moves_label = tk.Label(
            stats_frame,
            text="Moves: 0",
            font=("Arial", 12)
        )

        self.moves_label.grid(
            row=0,
            column=0,
            padx=25
        )


        self.time_label = tk.Label(
            stats_frame,
            text="Time: 00:00",
            font=("Arial", 12)
        )

        self.time_label.grid(
            row=0,
            column=1,
            padx=25
        )


        self.states_label = tk.Label(
            stats_frame,
            text="States: -",
            font=("Arial", 12)
        )

        self.states_label.grid(
            row=0,
            column=2,
            padx=25
        )


        self.algorithm_label = tk.Label(
            stats_frame,
            text="Algorithm: A*",
            font=("Arial", 12)
        )

        self.algorithm_label.grid(
            row=0,
            column=3,
            padx=25
        )


        # Buttons
        button_frame = tk.Frame(
            content
        )

        button_frame.pack(
            pady=20
        )


        tk.Button(
            button_frame,
            text="🎲 Random Puzzle",
            font=("Arial", 12, "bold"),
            width=16,
            command=self.random_puzzle
        ).grid(
            row=0,
            column=0,
            padx=8
        )


        tk.Button(
            button_frame,
            text="🔄 Reset",
            font=("Arial", 12, "bold"),
            width=12,
            command=self.reset_puzzle
        ).grid(
            row=0,
            column=1,
            padx=8
        )


        tk.Button(
            button_frame,
            text="🧠 Solve using A*",
            font=("Arial", 12, "bold"),
            width=16,
            command=self.solve_puzzle
        ).grid(
            row=0,
            column=2,
            padx=8
        )


        # Instructions
        instructions = tk.Label(
            content,
            text=(
                "Click a tile next to the empty space to move it.\n"
                "Use 'Solve using A*' to automatically find the solution."
            ),
            font=("Arial", 11),
            fg="#555555"
        )

        instructions.pack(
            pady=10
        )


    # ==========================================
    # CREATE PUZZLE BOARD
    # ==========================================

    def create_board(self):

        for widget in self.board_frame.winfo_children():
            widget.destroy()

        # Tile size based on puzzle size
        if self.k == 3:
            tile_font = ("Arial", 24, "bold")
            tile_width = 5
            tile_height = 2

        elif self.k == 4:
            tile_font = ("Arial", 18, "bold")
            tile_width = 4
            tile_height = 2

        else:  # 5x5
            tile_font = ("Arial", 14, "bold")
            tile_width = 3
            tile_height = 1

        for index, value in enumerate(self.board):

            row = index // self.k
            col = index % self.k

            if value == 0:
                text = ""
                bg = "#d1d5db"
            else:
                text = str(value)
                bg = "#f3f4f6"

            button = tk.Button(
                self.board_frame,
                text=text,
                font=tile_font,
                width=tile_width,
                height=tile_height,
                bg=bg,
                command=lambda i=index: self.tile_clicked(i)
            )

            button.grid(
                row=row,
                column=col,
                padx=4,
                pady=4
            )


    # ==========================================
    # TILE MOVEMENT
    # ==========================================

    def tile_clicked(self, index):

        zero = self.board.index(0)

        zero_row = zero // self.k

        zero_col = zero % self.k

        tile_row = index // self.k

        tile_col = index % self.k


        if (
            abs(zero_row - tile_row)
            + abs(zero_col - tile_col)
            == 1
        ):

            self.board[zero], self.board[index] = (
                self.board[index],
                self.board[zero]
            )

            self.moves_count += 1

            self.start_timer()

            self.update_statistics()

            self.create_board()


            if self.is_solved():

                self.stop_timer()

                messagebox.showinfo(
                    "🎉 Congratulations!",
                    f"Puzzle Solved!\n\n"
                    f"Total Moves: {self.moves_count}"
                )


    # ==========================================
    # TIMER
    # ==========================================

    def start_timer(self):

        if not self.timer_running:

            self.timer_running = True

            self.start_time = time.time()

            self.update_timer()


    def update_timer(self):

        if self.timer_running:

            elapsed = int(
                time.time() - self.start_time
            )

            minutes = elapsed // 60

            seconds = elapsed % 60

            self.time_label.config(
                text=f"Time: {minutes:02}:{seconds:02}"
            )

            self.root.after(
                1000,
                self.update_timer
            )


    def stop_timer(self):

        self.timer_running = False


    # ==========================================
    # STATISTICS
    # ==========================================

    def update_statistics(self):

        self.moves_label.config(
            text=f"Moves: {self.moves_count}"
        )


    # ==========================================
    # CHANGE SIZE
    # ==========================================

    def change_size(self, value):

        self.k = int(value)

        # Resize window based on puzzle size
        if self.k == 3:
            self.root.geometry("900x900")
        elif self.k == 4:
            self.root.geometry("950x1000")
        else:
            self.root.geometry("1050x1150")

        self.board = list(
            range(self.k * self.k)
        )

        self.moves_count = 0

        self.states_label.config(
            text="States: -"
        )

        self.stop_timer()

        self.time_label.config(
            text="Time: 00:00"
        )

        self.create_board()

        self.update_statistics()

    # ==========================================
    # RANDOM PUZZLE
    # ==========================================

    def random_puzzle(self):

        while True:

            board = list(
                range(self.k * self.k)
            )

            random.shuffle(board)

            if is_solvable(
                board,
                self.k
            ):

                break


        self.board = board

        self.moves_count = 0

        self.states_label.config(
            text="States: -"
        )

        self.stop_timer()

        self.time_label.config(
            text="Time: 00:00"
        )

        self.create_board()

        self.update_statistics()


    # ==========================================
    # RESET
    # ==========================================

    def reset_puzzle(self):

        if self.k == 3:

            self.board = [
                1, 2, 3,
                4, 5, 6,
                0, 7, 8
            ]

        else:

            self.board = list(
                range(self.k * self.k)
            )


        self.moves_count = 0

        self.states_label.config(
            text="States: -"
        )

        self.stop_timer()

        self.time_label.config(
            text="Time: 00:00"
        )

        self.create_board()

        self.update_statistics()


    # ==========================================
    # A* SOLVER
    # ==========================================

    def solve_puzzle(self):

        if self.is_solved():

            messagebox.showinfo(
                "Already Solved",
                "The puzzle is already solved!"
            )
            return

        self.states_label.config(
            text="States: Solving..."
        )

        self.root.update()

        def worker():

            start_time = time.time()
  
            solution, states_explored = solve_puzzle(
                self.board.copy(),
                self.k
            )

            elapsed = time.time() - start_time

            self.root.after(
                0,
                lambda: self.finish_solution(
                    solution,
                    states_explored,
                    elapsed
                )
            )

        threading.Thread(
            target=worker,
            daemon=True
        ).start()

    # ==========================================
    # SHOW A* SOLUTION
    # ==========================================

    def show_solution(
        self,
        solution,
        elapsed
    ):

        self.stop_timer()


        for move in solution:

            zero = self.board.index(0)


            if move == "UP":

                swap = zero - self.k

            elif move == "DOWN":

                swap = zero + self.k

            elif move == "LEFT":

                swap = zero - 1

            else:

                swap = zero + 1


            self.board[zero], self.board[swap] = (
                self.board[swap],
                self.board[zero]
            )


            self.moves_count += 1


            self.create_board()

            self.update_statistics()

            self.root.update()

            time.sleep(0.15)


        messagebox.showinfo(
            "A* Complete",
            f"Puzzle solved successfully!\n\n"
            f"Solution Moves: {len(solution)}\n"
            f"Execution Time: {elapsed:.4f} seconds"
        )

    def finish_solution(
        self,
        solution,
        states_explored,
        elapsed
    ):

        if not solution:

            self.states_label.config(
                text="States: No Solution"
            )

            messagebox.showwarning(
                "No Solution",
                "This puzzle cannot be solved."
            )

            return

        self.states_label.config(
            text=f"States: {states_explored}"
        )

        self.show_solution(
            solution,
            elapsed
        )
    # ==========================================
    # CHECK SOLVED
    # ==========================================

    def is_solved(self):

        goal = list(range(1, self.k * self.k))
        goal.append(0)

        return self.board == goal
        
    
    def show_instructions(self):

        messagebox.showinfo(
             "Instructions",
            "1. Choose puzzle size.\n"
            "2. Click Random Puzzle.\n"
            "3. Move tiles by clicking them.\n"
            "4. Or click Solve using A*.\n"
            "5. Arrange the tiles in order."
    )


    def show_about(self):

        messagebox.showinfo(
            "About",
            "Blockz Game\n\n"
            "N-Puzzle Solver\n"
            "Algorithm : A*\n"
            "Language  : Python\n"
            "GUI       : Tkinter\n\n"
            "Developed by Nakshatra"
        )


# ==========================================
# MAIN
# ==========================================

def main():

    root = tk.Tk()

    BlockzGUI(root)

    root.mainloop()


if __name__ == "__main__":

    main()