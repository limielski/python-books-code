import json
from pathlib import Path
from tempfile import TemporaryDirectory


state = {"version": 1, "warehouses": {
    "A": {"stock": 0, "devices": ["T1"]},
    "B": {"stock": 6, "devices": ["T2"]},
}}

with TemporaryDirectory() as directory:
    path = Path(directory) / "magazyny.json"
    text = json.dumps(state, ensure_ascii=False, indent=2, allow_nan=False)
    path.write_bytes((text + "\n").encode("utf-8"))
    recovered = json.loads(path.read_text(encoding="utf-8"))
    print(recovered == state, recovered is state)
    print(recovered["warehouses"]["A"]["devices"]
          is state["warehouses"]["A"]["devices"])
    print(path.read_bytes() == (text + "\n").encode("utf-8"))
