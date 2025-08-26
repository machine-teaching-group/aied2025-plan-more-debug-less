from pathlib import Path
from typing import Optional, Sequence

from subtasks.run_program import run_program
from utils.edit_distance_utils import compute_edit_distance, program_to_essential_tokens


def select_best_repair_by_ed(
    buggy_program: str,
    repairs: Sequence[str],
    test_cases: str,
    execution_path: Path,
    timeout: int = 5,
) -> Optional[str]:
    """
    Input a list of repair programs.
    Select the best repair program: The correct program with the shortest edit distance to the buggy program.
    """
    if len(repairs) == 0:
        return None

    correct_repairs = [r for r in repairs if 
                       run_program(r, test_cases, execution_path, timeout)[0]]
    # print(f"There are {len(correct_repairs)} correct repairs.")

    # Select the program with the shortest edit distance
    buggy_tokens = program_to_essential_tokens(buggy_program)
    best_repair, minimum_ed = None, 1e9
    for repair in correct_repairs:
        ed = compute_edit_distance(
            buggy_tokens, program_to_essential_tokens(repair)
        )
        if ed < minimum_ed:
            minimum_ed = ed
            best_repair = repair
            # print(f"Updated new best repair with edit distance {minimum_ed}")

    return best_repair


def select_best_solution_by_run_time(
    solutions: Sequence[str],
    test_cases: str,
    execution_path: Path,
    timeout: int = 5,
):
    """
    Input a list of solution programs.
    Select the best solution program: The correct program with the shortest running time.
    """
    if len(solutions) == 0:
        return None

    correct_solutions = []
    for sol in solutions:
        correctness, _, run_time = run_program(sol, test_cases, execution_path, timeout)
        if correctness:
            correct_solutions.append(
                (sol, run_time)
            )
    
    if len(correct_solutions) == 0:
        return None

    # Sort the correct solutions by their running time
    correct_solutions = sorted(correct_solutions, key=lambda x: x[1])
    best_solution = correct_solutions[0][0]

    return best_solution
