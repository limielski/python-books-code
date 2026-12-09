from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"
    for mode, text in (("x", "first\n"), ("a", "second\n"), ("w", "new\n")):
        file = open(path, mode, encoding="utf-8", newline="\n")
        try:
            file.write(text)
        finally:
            file.close()
        file = open(path, "r", encoding="utf-8")
        try:
            print(mode, repr(file.read()))
        finally:
            file.close()
    try:
        file = open(path, "x", encoding="utf-8")
    except FileExistsError:
        print("x: exists")
    else:
        file.close()
