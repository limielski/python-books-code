from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "absent" / "report.txt"
    try:
        file = open(path, "w", encoding="utf-8")
        try:
            file.write("ready")
        finally:
            file.close()
    except FileNotFoundError:
        print("Open failed")
    print("Exists:", path.exists())
