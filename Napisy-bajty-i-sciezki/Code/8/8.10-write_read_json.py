import json
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    path = Path(directory) / "raport.json"
    value = {"note": "Łączność", "ready": True}
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
    with path.open("r", encoding="utf-8") as stream:
        restored = json.load(stream)
    print(restored == value)
