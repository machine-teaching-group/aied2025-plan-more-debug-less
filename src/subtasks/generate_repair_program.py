import json
from pathlib import Path

from subtasks.select_best_repair import select_best_repair_by_ed, select_best_solution_by_run_time
from utils.ai_utils import ask_chatgpt


repair_prompt = [
    {
        "role": "system", 
        "content": None,
    },
    {
        "role": "user", 
        "content": """
{problem_description}
{buggy_program}
{command_tail}
        """.strip()}
]

prompt_components = {
    "system": {
        "repair": "You are a helpful teaching assistant. You are helping students learn to solve programming problems in an introductory Python programming course on data science. Below you are provided a student's current program for a Python programming problem. Your goal is to help the student by fixing their program.",
        "optimize": "You are a helpful teaching assistant. You are helping students learn to solve programming problems in an introductory Python programming course on data science. Below you are provided a student's current program for a Python programming problem. Your goal is to help the student by optimizing their program.",
    },
    "command_tail": {
        "repair": "Can you help the student fix the program? Make sure that you make minimal changes needed to fix the program.\n\nOutput only the fixed program in JSON format with the field name \"fixed_program\".",
        "optimize": "Can you help the student optimize the program to enhance speed, readability, and memory usage?\n\nOutput only the optimized program in JSON format with the field name \"optimized_program\".",
    }
}


def generate_repair_program(
        hint_type,
        problem_description,
        program_code,
        test_cases,
        execution_path: Path = Path("src/utils/execution"),
    ):
    if hint_type in {"plan", "debug"}:
        modification_type = "repair"
    elif hint_type == "optimize":
        modification_type = "optimize"
    else:
        raise ValueError("Invalid hint type")
    # Prepare a prompt
    prompt = repair_prompt
    prompt[0]["content"] = prompt_components["system"][modification_type]
    problem_description_component = f"Problem description:\n{problem_description}\n\n"
    buggy_program_component = f"Student's program:\n```\n{program_code}\n```\n\n"
    prompt[1]["content"] = prompt[1]["content"].format(
        problem_description=problem_description_component,
        buggy_program=buggy_program_component,
        command_tail=prompt_components["command_tail"][modification_type],
    )
    # print(f"Prompt for program repair:")
    # print(f"System: {prompt[0]['content']}")
    # print(f"User: {prompt[1]['content']}")
    # print("---")

    # Query AI for repairs
    repairs = []
    request_output = ask_chatgpt(
        messages=prompt,
        model='gpt-4o-2024-08-06',
        temperature=0.5,
        n=10,
        response_format="json_object",
    )

    for choice in request_output.choices:
        if choice.message and choice.message.content:
            llm_answer = choice.message.content
            llm_answer_json = json.loads(llm_answer)
            if hint_type in {"plan", "debug"} and "fixed_program" in llm_answer_json:
                llm_fix = llm_answer_json["fixed_program"]
            elif hint_type == "optimize" and "optimized_program" in llm_answer_json:
                llm_fix = llm_answer_json["optimized_program"]
            else:
                llm_fix = ""
            repairs.append(llm_fix)
        else:
            repairs.append("")

    # Select the best repair
    if modification_type == "repair":
        best_repair = select_best_repair_by_ed(program_code, repairs, test_cases, execution_path)
    else:
        best_repair = select_best_solution_by_run_time(repairs, test_cases, execution_path)

    return best_repair
