# app/output_formatter.py
import json

def parse_output(raw_output):
    """
    ממיר את הפלט של המודל ל-dict אם צריך.
    """
    if isinstance(raw_output, dict):
        return raw_output
    return json.loads(raw_output)


def format_hunt_output(structured_output):
    """
    מחזיר מחרוזת עם הפלט בפורמט קריא,
    כולל כותרות, JSON ו-PySpark code blocks.
    """
    output_lines = []

    # כותרת ראשית
    output_lines.append("=== Threat Hunt Report ===\n")

    # Loop על כל חלק ב-structured_output
    for key, value in structured_output.items():
        output_lines.append(f"--- {key} ---")
        if isinstance(value, list):
            for i, item in enumerate(value, start=1):
                if isinstance(item, dict):
                    output_lines.append(f"{i}.")
                    for subkey, subval in item.items():
                        # אם זה קוד PySpark
                        if subkey.lower() == "code":
                            output_lines.append(f"{subkey}:\n```\n{subval}\n```")
                        else:
                            output_lines.append(f"{subkey}: {subval}")
                else:
                    output_lines.append(f"- {item}")
        elif isinstance(value, str):
            # אם זה קוד PySpark
            if "\n" in value and ("spark." in value or "df." in value):
                output_lines.append(f"```\n{value}\n```")
            else:
                output_lines.append(value)
        else:
            output_lines.append(str(value))
        output_lines.append("")  # שורה ריקה אחרי כל חלק

    # JSON נוסף בסוף לשמירה
    output_lines.append("\n=== JSON Output ===")
    output_lines.append(json.dumps(structured_output, indent=2))

    return "\n".join(output_lines)