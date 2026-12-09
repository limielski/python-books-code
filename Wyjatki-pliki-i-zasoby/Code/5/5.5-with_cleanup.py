from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "report.txt"
    try:
        with open(path, "w", encoding="utf-8") as file:
            print("Inside:", file.closed)
            file.write("ready")
            raise ValueError("controlled failure")
    except ValueError:
        print("ValueError")
    print("Outside:", file.closed)
    print(path.read_text(encoding="utf-8"))
