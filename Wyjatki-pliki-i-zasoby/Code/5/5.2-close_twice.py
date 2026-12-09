from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "report.txt"
    file = open(path, "w", encoding="utf-8")
    try:
        file.write("ready")
    finally:
        file.close()
    print("Closed:", file.closed)
    file.close()
    print("Still closed:", file.closed)
    try:
        file.write("again")
    except ValueError:
        print("Write on closed file")
    print(path.read_text(encoding="utf-8"))
