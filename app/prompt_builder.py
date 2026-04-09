# app/prompt_builder.py
def build_prompt(user_input):
    template = f"""
You are a threat hunting assistant.
Input: {user_input}

Generate structured output with these fields:
- Hunt Title
- Hunt Objective
- Hypothesis Breakdown
- ATT&CK Mapping
- Required Telemetry
- Hunt Strategy
- PySpark Hunt Examples
- Pivot Ideas
- False Positives / Benign Explanations
- Detection Engineering Follow-up
- Confidence / Gaps
Format as JSON.
"""
    return template