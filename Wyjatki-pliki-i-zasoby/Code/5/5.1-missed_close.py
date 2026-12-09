from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "report.txt"
    file = open(path, "w", encoding="utf-8")
    try:
        try:
            file.write("Ada: 2")
            file.write(None)
            file.close()
        except TypeError:
            print("Closed after error:", file.closed)
    finally:
        file.close()
    print("Closed after cleanup:", file.closed)
