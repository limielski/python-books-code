from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "reading.txt"
    file = open(path, "w", encoding="utf-8", newline="\n")
    try:
        file.write("12\n15\n")
    finally:
        file.close()
    file = open(path, "r", encoding="utf-8")
    try:
        print(repr(file.read(2)))
        print(repr(file.read()))
        print(repr(file.read()))
        file.seek(0)
        print(repr(file.readline()))
    finally:
        file.close()
