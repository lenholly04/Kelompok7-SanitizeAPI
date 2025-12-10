from pathlib import Path
from flask import Flask, request, jsonify

app = Flask(__name__)

# Load character replacements from: app/replaced_chars.txt
# Format per line: a=4
REPLACEMENTS = {}
REPLACED_PATH = Path(__file__).resolve().parent / "replaced_chars.txt"

if REPLACED_PATH.exists():
    lines = REPLACED_PATH.read_text(encoding="utf-8").splitlines()
    for line in lines:
        if "=" in line:
            key, value = line.split("=", 1)
            REPLACEMENTS[key.lower()] = value

def replace_chars(text: str, replacements: dict) -> str:
    result = ""
    for ch in text:
        lower_ch = ch.lower()
        if lower_ch in replacements:
            result += replacements[lower_ch]
        else:
            result += ch
    return result

@app.post("/charreplacement")
def sanitize_endpoint():
    data = request.get_json(silent=True) or {}
    text = data.get("text", "")
    cleaned = replace_chars(text, REPLACEMENTS)
    return jsonify({"cleaned": cleaned})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)