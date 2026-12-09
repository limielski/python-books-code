from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "reading.txt"
    file = open(path, "w", encoding="utf-8", newline="\n")
    try:
        print("Written:", file.write("12\n15\n"))
    finally:
        file.close()

    file = open(path, "r", encoding="utf-8")
    try:
        text = file.read()
    finally:
        file.close()
    print(repr(text))
    print("Closed:", file.closed)
