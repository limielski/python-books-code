from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "report.txt"
    file = open(path, "w", encoding="utf-8", newline="\n")
    try:
        try:
            file.write("Ada: 2\n")
            file.write(None)
        finally:
            file.close()
    except TypeError:
        print("TypeError")
    print("Closed:", file.closed)
    print(repr(path.read_text(encoding="utf-8")))
