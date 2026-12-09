import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory


def save(path, state):
    if type(state) is not dict or set(state) != {"count"}:
        raise ValueError("invalid fields")
    count = state["count"]
    if type(count) is not int or count < 0:
        raise ValueError("invalid count")
    data = json.dumps(state, allow_nan=False).encode("utf-8")
    with TemporaryDirectory(dir=path.parent) as folder:
        candidate = Path(folder) / "candidate.json"
        with open(candidate, "wb") as file:
            file.write(data)
            file.flush()
            os.fsync(file.fileno())
        os.replace(candidate, path)


with TemporaryDirectory() as folder:
    path = Path(folder) / "state.json"
    save(path, {"count": 2})
    previous = path.read_bytes()
    try:
        save(path, {"count": -1})
    except ValueError:
        print("Preserved:", path.read_bytes() == previous)
    save(path, {"count": 3})
    print("New:", json.loads(path.read_text(encoding="utf-8")))
