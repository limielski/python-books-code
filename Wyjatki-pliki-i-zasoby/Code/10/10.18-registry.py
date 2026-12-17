import json
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

today = date(2028, 1, 1)
with TemporaryDirectory() as folder:
    path = Path(folder) / "terms.jsonl"
    with path.open("w", encoding="utf-8") as file:
        for name, due in [("A", date(2027, 12, 31)),
                          ("B", date(2028, 1, 2))]:
            card = {"name": name, "due": due.isoformat()}
            print(json.dumps(card), file=file)

    with path.open(encoding="utf-8") as file:
        for line in file:
            card = json.loads(line)
            due = date.fromisoformat(card["due"])
            print(card["name"], (due - today).days)
