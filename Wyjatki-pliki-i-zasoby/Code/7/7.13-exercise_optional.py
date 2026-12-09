from pathlib import Path
from tempfile import TemporaryDirectory


def read_optional(path):
    try:
        file = open(path, encoding="utf-8")
    except FileNotFoundError:
        return "missing", None
    with file:
        return "ok", file.read()


with TemporaryDirectory() as folder:
    path = Path(folder) / "report"
    print(read_optional(path))
    path.touch()
    print(read_optional(path))
    path.write_text("0", encoding="utf-8")
    print(read_optional(path))
