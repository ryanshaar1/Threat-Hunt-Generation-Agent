# app/main.py
from orchestrator import run_hunt
from output_formatter import parse_output, format_hunt_output

model_name = "qwen2.5-coder:7b-base-q8_0"

user_input = input("Enter your hypothesis, threat intel or IOC: ")

# שלב 1: הרצת ה-hunt
raw_output = run_hunt(user_input, model_name)

# שלב 2: parse dict
structured_output = parse_output(raw_output)

# שלב 3: format והצגה
formatted = format_hunt_output(structured_output)
print(formatted)