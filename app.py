"""Flask app: serves the UI with model values produced by train.py."""
import json
import re
from pathlib import Path
from flask import Flask, jsonify, request

BASE = Path(__file__).parent
MODEL = json.loads((BASE / "model.json").read_text())
KEYS = ["rc", "sa", "wa", "ra", "h", "orient", "ga", "gad"]
LIMITS = {"heat": (6.0, 43.1), "cool": (10.9, 48.0)}

app = Flask(__name__)


def build_page():
    html = (BASE / "templates" / "index.html").read_text(encoding="utf-8")
    for key, name in (("heat", "HEAT"), ("cool", "COOL")):
        for var, field in (("MODEL", "coef"), ("TEST", "test")):
            line = f"var {var}_{name}={json.dumps(MODEL[key][field], separators=(',', ':'))};"
            html, n = re.subn(rf"var {var}_{name}=.*?;", lambda _: line, html, count=1)
            if n != 1:
                raise RuntimeError(f"{var}_{name} not found in index.html")
    return html


PAGE = build_page()


@app.get("/")
def home():
    return PAGE


@app.get("/api/predict")
def predict():
    try:
        x = [float(request.args[k]) for k in KEYS]
    except (KeyError, ValueError):
        return jsonify(error=f"numeric query params required: {', '.join(KEYS)}"), 400
    result = {}
    for key, (lo, hi) in LIMITS.items():
        c = MODEL[key]["coef"]
        value = c[0] + sum(a * b for a, b in zip(c[1:], x))
        result[key] = round(min(hi, max(lo, value)), 2)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
