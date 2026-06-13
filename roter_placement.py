"""
Wireless Router Placement Solver
--------------------------------
This script solves the problem of placing N wireless routers on an N x N grid
(representing an office) such that no two routers interfere with each other.

This is modeled using the N-Queens logic, where router signals spread
horizontally, vertically, and diagonally, meaning no two routers can share
the same row, column, or diagonal.

Algorithm: Recursive Backtracking
Language: Python 3
Author: DAA Project Assistant
"""

import time


class RouterPlacementSolver:
    def __init__(self, n):
        """
        Initializes the office grid of size N x N.
        0 represents an empty cell, and 1 represents a placed router.
        """
        self.n = n
        self.grid = [[0 for _ in range(n)] for _ in range(n)]
        self.solution_found = False

    def is_safe(self, row, col):
        """
        Checks if it is safe to place a router at grid[row][col].
        Since routers are placed column by column from left to right,
        only the left side needs to be checked.
        """

        # Check row on the left side
        for i in range(col):
            if self.grid[row][i] == 1:
                return False

        # Check upper-left diagonal
        r, c = row, col
        while r >= 0 and c >= 0:
            if self.grid[r][c] == 1:
                return False
            r -= 1
            c -= 1

        # Check lower-left diagonal
        r, c = row, col
        while r < self.n and c >= 0:
            if self.grid[r][c] == 1:
                return False
            r += 1
            c -= 1

        return True

    def solve(self, col=0):
        """
        Solves the router placement problem using recursive backtracking.
        """

        # Base case: all routers placed
        if col >= self.n:
            self.solution_found = True
            return True

        # Try placing a router in each row of current column
        for row in range(self.n):
            if self.is_safe(row, col):

                # Place router
                self.grid[row][col] = 1

                # Recur for next column
                if self.solve(col + 1):
                    return True

                # Backtrack
                self.grid[row][col] = 0

        return False

    def print_solution_matrix(self):
        """
        Prints the binary matrix representation.
        """
        print("Solution Matrix (Binary):")
        for row in self.grid:
            print("  " + str(row))
        print()

    def print_visual_grid(self):
        """
        Prints a user-friendly visual representation.
        """
        print("Visual Office Grid Layout:")
        print("  +" + "---+" * self.n)

        for r in range(self.n):
            row_str = "  |"
            for c in range(self.n):
                cell = " R " if self.grid[r][c] == 1 else " . "
                row_str += cell + "|"

            print(row_str)
            print("  +" + "---+" * self.n)

        print()

    def count_routers(self):
        """
        Counts total routers placed.
        """
        return sum(row.count(1) for row in self.grid)


def display_complexities():
    """
    Displays complexity analysis.
    """
    print("=" * 60)
    print("                ALGORITHMIC COMPLEXITY ANALYSIS")
    print("=" * 60)

    print("1. Time Complexity: O(N!)")
    print("   - Backtracking explores possible placements column by column.")
    print("   - Worst-case complexity remains O(N!).")

    print("\n2. Space Complexity: O(N^2) + O(N)")
    print("   - O(N^2) for the grid.")
    print("   - O(N) for recursion stack.")

    print("=" * 60)
    print()


def display_relationship_explanation():
    """
    Explains mapping between N-Queens and Router Placement.
    """
    print("=" * 60)
    print("      RELATION TO N-QUEEN PROBLEM & ROUTER INTERFERENCE")
    print("=" * 60)

    print("1. Chess Queen vs. Wireless Router:")
    print("   - Queens attack along rows, columns, and diagonals.")
    print("   - Routers may interfere along rows, columns, and diagonals.")

    print("\n2. Problem Mapping:")
    print("   - Board Size (N x N)      ==> Office Grid Layout")
    print("   - Queen Placement         ==> Router Placement")
    print("   - Attack Paths            ==> Signal Interference Paths")

    print("\n3. Goal:")
    print("   - Place N routers such that no two interfere.")
    print("   - Equivalent to solving the N-Queens problem.")

    print("=" * 60)
    print()


def run_solver_for_n(n, label=""):
    """
    Runs the solver and displays results.
    """

    header = f" RUNNING SOLVER FOR N = {n} {label} "

    print("-" * len(header))
    print(header)
    print("-" * len(header))

    start_time = time.perf_counter()

    solver = RouterPlacementSolver(n)
    success = solver.solve()

    end_time = time.perf_counter()
    elapsed_ms = (end_time - start_time) * 1000

    if success:
        solver.print_solution_matrix()
        solver.print_visual_grid()

        print(f"Total Routers Placed: {solver.count_routers()} / {n}")
        print(f"Execution Time: {elapsed_ms:.4f} ms")
    else:
        print(f"No valid placement exists for N = {n}.")
        print(f"Execution Time: {elapsed_ms:.4f} ms")

    print("\n" + "=" * 60 + "\n")


def main():
    print("=" * 60)
    print("     WIRELESS ROUTER PLACEMENT SOLVER (N-QUEEN BACKTRACKING)")
    print("=" * 60)

    display_complexities()
    display_relationship_explanation()

    # Demonstration Runs
    print(">>> DEMONSTRATION RUN FOR N = 4 AND N = 8 <<<\n")

    run_solver_for_n(4, "(Sample N=4)")
    run_solver_for_n(8, "(Sample N=8)")

    # Interactive Mode
    print(">>> INTERACTIVE SOLVER <<<")

    while True:
        try:
            val = input(
                "Enter grid size N (or press Enter to exit): "
            ).strip()

            if not val:
                print("Exiting. Thank you!")
                break

            n = int(val)

            if n <= 0:
                print("Grid size must be a positive integer.")
                continue

            if n > 15:
                print(
                    "Warning: N > 15 may take significant time "
                    "due to O(N!) complexity."
                )

                confirm = input(
                    "Are you sure you want to proceed? (y/n): "
                ).strip().lower()

                if confirm != "y":
                    continue

            run_solver_for_n(n, f"(User Input N={n})")

        except ValueError:
            print("Invalid input. Please enter a valid integer.")

        except KeyboardInterrupt:
            print("\nExiting. Thank you!")
            break


if __name__ == "__main__":
    main()