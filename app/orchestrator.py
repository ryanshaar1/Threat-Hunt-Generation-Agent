# app/orchestrator.py
from prompt_builder import build_prompt
from ollama_client import run_model
from output_formatter import parse_output

def run_hunt(user_input, model_name):
    # 1. בונה prompt מותאם ל‑agent
    prompt = build_prompt(user_input)
    
    # 2. שולח ל‑Ollama
    raw_output = run_model(prompt, model_name)
    
    # 3. פורמט את התשובה (JSON / Markdown)
    structured_output = parse_output(raw_output)
    
    return structured_output