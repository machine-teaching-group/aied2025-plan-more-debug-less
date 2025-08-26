# Plan More, Debug Less: Applying Metacognitive Theory to AI-Assisted Programming Education

This repository contains the implementation of the techniques for **AI**-generated hints based on **M**etacognitive **S**caffolds (AIMS hints), introduced in the [**AIED 2025**](https://aied2025.itd.cnr.it/) paper titled [**Plan More, Debug Less: Applying Metacognitive Theory to AI-Assisted Programming Education**](https://link.springer.com/chapter/10.1007/978-3-031-98414-3_1).



## Repository Structure

The repository is organized as follows:
- `src/`: Contains the source code for the AIMS hints implementation.
- `data/`: Contains three examples of the input data used for generating hints. Each example corresponds to one type of support (planning, debugging, or optimization), including a problem description, a buggy solution, a reflection, a set of test cases, and the expected output from a correct solution.


## Requirements

The implementation requires Python (version >= 3.13) to run. Essential packages can be installed by running `pip install -r requirements.txt`.

The techniques require an OpenAI's API key to query their models. It is assumed this API key has been set as an environment variable (e.g., using `export OPENAI_API_KEY=<Your-API-key>`).


## Usage
To generate AIMS hints, run the following commands in the terminal.

**Planning Hint Example:**
```bash
python src/aims_hints.py \
    --problem_description data/example_planning/problem_description.txt \
    --program data/example_planning/program.py \
    --reflection data/example_planning/reflection.txt \
    --hint_type planning \
    --test_cases data/example_planning/test_cases.py \
    --expected_output data/example_planning/expected_output.txt
```

**Debugging Hint Example:**
```bash
python src/aims_hints.py \
    --problem_description data/example_debugging/problem_description.txt \
    --program data/example_debugging/program.py \
    --reflection data/example_debugging/reflection.txt \
    --hint_type debugging \
    --test_cases data/example_debugging/test_cases.py \
    --expected_output data/example_debugging/expected_output.txt
```

**Optimization Hint Example:**
```bash
python src/aims_hints.py \
    --problem_description data/example_optimization/problem_description.txt \
    --program data/example_optimization/program.py \
    --reflection data/example_optimization/reflection.txt \
    --hint_type optimization \
    --test_cases data/example_optimization/test_cases.py \
    --expected_output data/example_optimization/expected_output.txt
```