import argparse
from subtasks.generate_hint import generate_hint
from subtasks.generate_repair_program import generate_repair_program
from subtasks.run_program import run_program


def main(args):
    with open(args.problem_description, "r") as f:
        problem_description = f.read()

    with open(args.program, "r") as f:
        program_code = f.read()

    with open(args.reflection, "r") as f:
        reflection = f.read()

    with open(args.test_cases, "r") as f:
        test_cases = f.read()

    with open(args.expected_output, "r") as f:
        expected_output = f.read()

    if args.hint_type == "planning":
        generate_planning_hint(problem_description, program_code, reflection, test_cases, expected_output)
    elif args.hint_type == "debugging":
        generate_debugging_hint(problem_description, program_code, reflection, test_cases, expected_output)
    elif args.hint_type == "optimization":
        generate_optimization_hint(problem_description, program_code, reflection, test_cases, expected_output)
    else:
        raise ValueError("Invalid hint type")


def generate_planning_hint(problem_description, program_code, reflection, test_cases, expected_output):
    # Run student's program
    correctness, buggy_output, _ = run_program(program_code, test_cases)

    if correctness:
        print("The program seems already correct.")
        return

    solution_program = generate_repair_program(
        "plan",
        problem_description,
        program_code,
        test_cases,
    )
    # print(f"Generated solution Program: {solution_program}")

    # Generate a hint for the student
    hint = generate_hint(
        "plan",
        problem_description,
        program_code,
        reflection,
        buggy_output,
        expected_output,
        solution_program,
    )
    print(f"Generated Hint: {hint}")


def generate_debugging_hint(problem_description, program_code, reflection, test_cases, expected_output):
    # Run student's program to obtain output
    correctness, buggy_output, _ = run_program(program_code, test_cases)

    if correctness:
        print("The program seems already correct.")
        return

    repair_program = generate_repair_program(
        "debug",
        problem_description,
        program_code,
        test_cases,
    )
    # print(f"Generated repair Program: {repair_program}")

    hint = generate_hint(
        "debug",
        problem_description,
        program_code,
        reflection,
        buggy_output,
        expected_output,
        repair_program,
    )
    print(f"Generated Hint: {hint}")


def generate_optimization_hint(problem_description, program_code, reflection, test_cases, expected_output):
    
    optimized_program = generate_repair_program(
        "optimize",
        problem_description,
        program_code,
        test_cases,
    )
    # print(f"Generated optimized Program: {optimized_program}")

    hint = generate_hint(
        "optimize",
        problem_description,
        program_code,
        reflection,
        None,
        None,
        optimized_program,
    )
    print(f"Generated Hint: {hint}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate AIMS hints")
    parser.add_argument("--problem_description", type=str, required=True, help="Path to the problem description file")
    parser.add_argument("--program", type=str, required=True, help="Path to the program file")
    parser.add_argument("--reflection", type=str, required=False, default=None, help="Path to the reflection file")
    parser.add_argument("--hint_type", type=str, required=True, choices=["planning", "debugging", "optimization"], help="Type of hint to generate")
    parser.add_argument("--test_cases", type=str, required=True, help="Path to the test cases file")
    parser.add_argument("--expected_output", type=str, required=True, help="Path to the expected output file")

    args = parser.parse_args()

    main(args)
