from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    path = Path(directory) / "log.txt"
    with path.open("w", encoding="utf-8",
                   newline="\n") as stream:
        stream.write("ą\n")

    print(path.read_bytes().hex(" "))
