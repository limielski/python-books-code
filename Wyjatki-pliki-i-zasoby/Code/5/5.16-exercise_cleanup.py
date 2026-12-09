from pathlib import Path
from tempfile import TemporaryDirectory


def read_number(path):
    with open(path, encoding="utf-8") as file:
        return int(file.read())


with TemporaryDirectory() as folder:
    path = Path(folder) / "reading.txt"
    for text in ("12", "brak"):
        path.write_text(text, encoding="utf-8")
        try:
            print(read_number(path))
        except ValueError:
            print("Invalid number")
