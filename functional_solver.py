# functional_solver.py
# Pure functional N Queens solver in Python using map, filter, and reduce
N = 8

from typing import List
from functools import reduce

def is_safe(queens: List[int], row: int, col: int) -> bool:
    """
    Pure function: check if placing a queen at (row, col) is safe.
    queens: list of column positions for queens in previous rows
    """
    def check(prev):
        r, c = prev
        return col != c and abs(row - r) != abs(col - c)

    return all(map(check, enumerate(queens)))

def solve_n_queens(n: int, row: int = 0, queens: List[int] = None) -> List[List[int]]:
    """
    Pure recursive solver for N Queens.
    Returns a list of solutions, each solution is a list of column positions.
    """
    if queens is None:
        queens = []

    if row == n:
        return [queens]  # base case: found a solution

    # Generate safe columns using filter
    safe_cols = filter(lambda col: is_safe(queens, row, col), range(n))

    # Map each safe column to recursive solutions
    mapped_solutions = map(lambda col: solve_n_queens(n, row + 1, queens + [col]), safe_cols)

    # Flatten the list of lists using reduce
    return reduce(lambda acc, sols: acc + sols, mapped_solutions, [])

def format_solution(solution: List[int]) -> List[str]:
    """
    Pure function: convert solution into board representation.
    """
    n = len(solution)

    def row_string(c: int) -> str:
        return "".join(map(lambda col: "Q" if col == c else ".", range(n)))

    return list(map(row_string, solution))

def count_solutions(n: int) -> int:
    """
    Pure function: return number of solutions for N Queens.
    """
    return len(solve_n_queens(n))

def board_with_indices(solution: List[int]) -> List[str]:
    """
    Pure function: return board rows with row indices included.
    """
    def add_index(pair):
        i, row = pair
        return f"{i+1:2d} {row}"

    return list(map(add_index, enumerate(format_solution(solution))))

def get_example_output(n = N, limit: int = 3) -> dict:
    """
    Pure function: return a dictionary with solution count and sample boards.
    """
    solutions = solve_n_queens(n)
    return {
        "solution_count": len(solutions),
        "sample_solutions": list(map(board_with_indices, solutions[:limit]))
    }

# Example usage:
result = get_example_output(N)
print(result["solution_count"])       # 92
for sol in result["sample_solutions"]:
    for row in sol:
        print(row)

    print()

