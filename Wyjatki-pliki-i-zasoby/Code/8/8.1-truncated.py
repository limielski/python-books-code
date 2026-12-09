from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "state.json"
    path.write_text('{"count": 2}', encoding="utf-8")
    try:
        with open(path, "w", encoding="utf-8") as file:
            file.write("{")
            raise OSError("training interruption")
    except OSError:
        print("Closed:", file.closed)
        print("Content:", path.read_text(encoding="utf-8"))
