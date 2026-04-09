import requests
import json
import re

def run_model(prompt, model_name):
    url = "http://localhost:11434/v1/completions"
    payload = {
        "model": model_name,
        "prompt": prompt,
        "temperature": 0.2,
        "max_tokens": 2048
    }
    response = requests.post(url, json=payload)
    text = response.json()["choices"][0]["text"]

    # הסרת ```json ... ``` אם יש
    text = re.sub(r"```json\s*", "", text)
    text = re.sub(r"```", "", text)

    # ניסיון לפרסר ל-JSON
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {"raw_text": text}