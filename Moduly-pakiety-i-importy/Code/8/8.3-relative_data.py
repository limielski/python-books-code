import json
from pathlib import Path


def load_data():
    path = Path("t7r08_lab/dane/kalibracja.json")
    return json.loads(path.read_text(encoding="utf-8"))
