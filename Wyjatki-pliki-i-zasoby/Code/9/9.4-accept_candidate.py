import json
from pathlib import Path
from tempfile import TemporaryDirectory


def restore(path, current):
    try:
        file = open(path, encoding="utf-8")
    except FileNotFoundError:
        return "missing", current
    with file:
        text = file.read()
    try:
        candidate = json.loads(text)
    except json.JSONDecodeError:
        return "syntax", current
    if type(candidate) is not dict or set(candidate) != {"count"}:
        return "invalid", current
    if type(candidate["count"]) is not int or candidate["count"] < 0:
        return "invalid", current
    return "ok", candidate


with TemporaryDirectory() as folder:
    path = Path(folder) / "state.json"
    current = {"count": 2}
    for text in (None, "{", '{"count": true}', '{"count": 4}'):
        if text is not None:
            path.write_text(text, encoding="utf-8")
        status, result = restore(path, current)
        print(status, result is current, result["count"])
