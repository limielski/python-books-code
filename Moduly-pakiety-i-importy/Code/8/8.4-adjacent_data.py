import json
from pathlib import Path


def load_data():
    base = Path(__file__).parent
    path = base / "dane" / "kalibracja.json"
    return json.loads(path.read_text(encoding="utf-8"))
