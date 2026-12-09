from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "report.txt"
    with open(path, "w", encoding="utf-8") as file:
        alias = file
        file.write("ready")
        print("Same object:", alias is file)
    print("Alias closed:", alias.closed)
    with open(path, encoding="utf-8") as reader:
        print("New object:", reader is not alias)
        print(reader.read())
