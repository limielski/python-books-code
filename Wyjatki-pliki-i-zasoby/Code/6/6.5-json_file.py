import json
from pathlib import Path
from tempfile import TemporaryDirectory

data = {"name": "sprzęgło", "count": 2}
with TemporaryDirectory() as folder:
    path = Path(folder) / "data.json"
    with open(path, "w", encoding="utf-8", newline="\n") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
        file.write("\n")
    print(path.read_text(encoding="utf-8"), end="")
    with open(path, encoding="utf-8") as file:
        restored = json.load(file)
    print("Equal:", restored == data)
    print("Closed:", file.closed)
