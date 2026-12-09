from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "report.txt"
    text = "żółć\n"
    file = open(path, "w", encoding="utf-8", newline="\n")
    try:
        print("Written:", file.write(text))
    finally:
        file.close()
    file = open(path, "rb")
    try:
        raw = file.read()
    finally:
        file.close()
    print("Bytes:", len(raw))
    print(raw.hex(" "))
    file = open(path, "r", encoding="utf-8")
    try:
        print("Same text:", file.read() == text)
    finally:
        file.close()
