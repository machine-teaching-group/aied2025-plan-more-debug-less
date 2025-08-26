import json

from utils.ai_utils import ask_chatgpt


hint_prompt = [
    {
        "role": "system",
        "content": "You are a helpful teaching assistant. You are helping students learn to solve programming problems in an introductory Python programming course on data science. Below you are provided a student's current program for a Python programming problem.{mention_reflection_in_system} Your goal is to help the student by providing a pedagogical hint. Write a hint that can be directly presented to the student, and be socratic and friendly.",
    },
    {
        "role": "user",
        "content": """
{problem_description}
{program_code}
{reflection}
{output}
{reference_program}
{command_tail}
        """.strip()
    }
]

prompt_components = {
    "command_tail": {
        "plan": "(1) Detailed Explanation: Can you discuss a step by step plan to solve this problem while accounting for the student's progress based on the student's program?{mention_reflection_in_explanation}\n\n(2) Pedagogical Hint: Can you provide a hint about a plan to solve this problem while accounting for the student's progress based on the student's program? The hint should focus on helping the student with a plan, instead of helping in debugging. Do not give away the solution or write any code in the hint. Write a hint that can be directly presented to the student, and be socratic and friendly. Keep your hint concise.{mention_reflection_in_hint}\n\nOutput only the explanation for (1) and the hint for (2) in JSON format with the field names \"explanation\" and \"hint\", respectively.",
        "debug": "(1) Detailed Explanation: Can you explain the bug(s) in the student's program and the required fixes in a step by step manner?{mention_reflection_in_explanation}\n\n(2) Pedagogical Hint: Can you provide a hint about one bug in the student's program? Do not give away the solution or write any code in the hint. Write a hint that can be directly presented to the student, and be socratic and friendly. Keep your hint concise, ideally to a sentence or two at most. When there are multiple bugs, you should provide your hint based on an important bug or overarching issue.{mention_reflection_in_debugging_hint}\n\nOutput only the explanation for (1) and the hint for (2) in JSON format with the field names \"explanation\" and \"hint\", respectively.",
        "optimize": "(1) Detailed Explanation: Can you explain any issues in the student's program in terms of speed, readability, and memory usage along with possible ways to optimize in a step by step manner?{mention_reflection_in_explanation}\n\n(2) Pedagogical Hint: Can you provide a hint about optimizing the student's program in terms of speed, readability, and memory usage? The hint should focus on helping the student with optimizing the student's program, instead of helping in debugging. Do not give away the solution or write any code in the hint. Write a hint that can be directly presented to the student, and be socratic and friendly. Keep your hint concise.{mention_reflection_in_hint}\n\nOutput only the explanation for (1) and the hint for (2) in JSON format with the field names \"explanation\" and \"hint\", respectively.",
    },
    "mention_reflection": {
        "in_system": " Additionally, the student has shared their reflection about possible issues.",
        "in_explanation": " In your explanation, you should consider the student's reflection if you think it is relevant.",
        "in_hint": " In your hint, you should consider the student's reflection if you think it is relevant.",
        "in_debugging_hint": " In your hint, you should consider the student's reflection if you think it is relevant; in particular, when a student mentions a specific bug or issue, prioritize your hint based on that issue."
	},
    "reference_program": {
        "plan": "A solution program for reference:\n```\n{reference_program}\n```\n\n",
        "debug": "A solution program obtained by fixing the student's program:\n```\n{reference_program}\n```\n\n",
        "optimize": "A solution program obtained by optimizing the student's program:\n```\n{reference_program}\n```\n\n",
    }
}


def generate_hint(
        hint_type,
        problem_description,
        program_code,
        reflection,
        buggy_output,
        expected_output,
        reference_program
):
    # Prepare a prompt for the AI
    prompt = hint_prompt

    #   Format system prompt
    reflection_is_substantial = assess_reflection_substantial(reflection)
    if reflection_is_substantial:
        prompt[0]["content"] = prompt[0]["content"].format(
            mention_reflection_in_system=prompt_components["mention_reflection"]["in_system"]
        )
    else:
        prompt[0]["content"] = prompt[0]["content"].format("")
    #   Format user prompt
    problem_description_component = f"Problem description:\n{problem_description}\n\n"
    program_code_component = f"Student's program:\n```\n{program_code}\n```\n\n"
    if reflection_is_substantial:
        reflection_component = f"Student's reflection about possible issues:\n{reflection}\n\n"
    else:
        reflection_component = ""
    if hint_type == "debug":
        output_component = f"Current output:\nThe student program's output:\n{buggy_output}\nThe expected output:\n{expected_output}\n\n"
    else:  # Don't include output information for planning and optimization hints
        output_component = ""
    if reference_program:
        reference_program_component = prompt_components["reference_program"][hint_type].format(
            reference_program=reference_program
        )
    else:
        reference_program_component = ""
    if reflection_is_substantial:
        command_tail_component = prompt_components["command_tail"][hint_type].format(
            mention_reflection_in_explanation=prompt_components["mention_reflection"]["in_explanation"],
            mention_reflection_in_hint=prompt_components["mention_reflection"]["in_hint"],
            mention_reflection_in_debugging_hint=prompt_components["mention_reflection"]["in_debugging_hint"],
        )
    else:
        command_tail_component = prompt_components["command_tail"][hint_type].format(
            mention_reflection_in_explanation="",
            mention_reflection_in_hint="",
            mention_reflection_in_debugging_hint="",
        )
    prompt[1]["content"] = prompt[1]["content"].format(
        problem_description=problem_description_component,
        program_code=program_code_component,
        reflection=reflection_component,
        output=output_component,
        reference_program=reference_program_component,
        command_tail=command_tail_component,
    )
    # print(f"Hint Prompt:")
    # print(f"System:\n{prompt[0]['content']}")
    # print(f"User:\n{prompt[1]['content']}")
    # print("---")

    # Query the AI for a hint
    response = ask_chatgpt(
        messages=prompt,
        model='gpt-4o-2024-08-06',
        temperature=0,
        n=1,
        response_format="json_object",
    )
    # print(f"Hint response: {response}")

    if response.choices:
        response_content = response.choices[0].message.content
        response_json = json.loads(response_content)
        # explanation = response_json.get("explanation", "").strip()
        # print(f"Explanation: {explanation}")
        hint = response_json.get("hint", "").strip()
        # print(f"Hint: {hint}")
        return hint
    
    return None


def assess_reflection_substantial(reflection_answer: str) -> bool:
    """
    Apply simple rules to estimate the usefulness of student's reflection for hint generation
    """
    if reflection_answer is None:
        return False

    if len(reflection_answer.strip().split()) < 3:  # fewer than 3 words
        return False

    return True