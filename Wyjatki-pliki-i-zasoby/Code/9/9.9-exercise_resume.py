import json
from pathlib import Path
from tempfile import TemporaryDirectory


def advance(state):
    state["count"] += 1


with TemporaryDirectory() as folder:
    path = Path(folder) / "state.json"
    current = {"count": 2}
    path.write_text(json.dumps(current), encoding="utf-8")
    restored = json.loads(path.read_text(encoding="utf-8"))
    advance(restored)
    print("Current:", current["count"])
    print("Restored:", restored["count"])
    print("On disk:", json.loads(path.read_text(encoding="utf-8")))
