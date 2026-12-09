from pathlib import Path
from tempfile import TemporaryDirectory

def save(path, text):
    file = open(path, "w", encoding="utf-8", newline="\n")
    try:
        return file.write(text)
    finally:
        file.close()

def load(path):
    file = open(path, "r", encoding="utf-8", newline="\n")
    try:
        return file.read()
    finally:
        file.close()

with TemporaryDirectory() as folder:
    path = Path(folder) / "report.txt"
    text = "Czujnik: gotowość\n"
    print("Written:", save(path, text))
    print("Equal:", load(path) == text)
    save(path, "")
    print("Empty:", repr(load(path)))
