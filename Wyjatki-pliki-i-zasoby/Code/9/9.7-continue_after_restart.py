import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def validate(document):
    if type(document) is not dict or set(document) != {"version", "count", "total"}:
        raise ValueError("Niepoprawne pola")
    if type(document["version"]) is not int or document["version"] != 1:
        raise ValueError("Nieobsługiwana wersja")
    for field in ("count", "total"):
        if type(document[field]) is not int or document[field] < 0:
            raise ValueError(f"Niepoprawna wartość: {field}")
    if document["count"] == 0 and document["total"] != 0:
        raise ValueError("Pusta seria musi mieć sumę zero")


def append(state, reading):
    state["count"] += 1
    state["total"] += reading


def write_initial(path, state):
    validate(state)
    path.write_text(json.dumps(state), encoding="utf-8")


def resume(path):
    candidate = json.loads(path.read_text(encoding="utf-8"))
    validate(candidate)
    append(candidate, 5)
    print(json.dumps(candidate, sort_keys=True))


if len(sys.argv) == 1:
    live = {"version": 1, "count": 2, "total": 10}
    with TemporaryDirectory() as directory:
        path = Path(directory) / "odczyty.json"
        subprocess.run(
            [sys.executable, __file__, "save", str(path)], check=True
        )
        saved = path.read_bytes()
        append(live, 3)
        print(json.loads(saved) == live)
        completed = subprocess.run(
            [sys.executable, __file__, "resume", str(path)],
            capture_output=True, text=True, check=True,
        )
        append(live, 5)
        print(json.loads(completed.stdout) == live, live)
        print(path.read_bytes() == saved)
else:
    command, filename = sys.argv[1:]
    if command == "save":
        state = {"version": 1, "count": 2, "total": 10}
        append(state, 3)
        write_initial(Path(filename), state)
    elif command == "resume":
        resume(Path(filename))
    else:
        raise ValueError("Nieznane polecenie")
