from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "report.txt"
    report = "Zapas: 6\n"
    file = open(path, "w", encoding="utf-8", newline="\n")
    try:
        file.write(report)
    finally:
        file.close()

    del report
    print("File exists:", path.is_file())
    file = open(path, "r", encoding="utf-8")
    try:
        print(file.read(), end="")
    finally:
        file.close()
