import json
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    base = Path(directory) / "pomiar"
    base.mkdir()
    path = base / "wynik.txt"
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write("Wynik: ą\n")

    manifest = {
        "name": path.name,
        "encoding": "utf-8",
        "size": path.stat().st_size,
    }
    with (base / "manifest.json").open(
        "x", encoding="utf-8", newline="\n"
    ) as stream:
        json.dump(manifest, stream, indent=2)
    print(manifest["size"])
