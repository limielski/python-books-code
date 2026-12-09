import json
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "data.json"
    path.write_text('{"count": 2}', encoding="utf-8")
    try:
        text = json.dumps({"count": {1, 2}}, allow_nan=False)
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)
    except TypeError:
        print("Serialization failed")
    print(path.read_text(encoding="utf-8"))
    try:
        json.dumps({"value": float("nan")}, allow_nan=False)
    except ValueError:
        print("Nonstandard number rejected")
