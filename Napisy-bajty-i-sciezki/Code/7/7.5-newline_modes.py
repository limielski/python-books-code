from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    path = Path(directory) / "lines.txt"
    path.write_bytes(b"A\r\nB\nC\r")

    with path.open("r", encoding="utf-8",
                   newline=None) as stream:
        print(repr(stream.read()))

    with path.open("r", encoding="utf-8",
                   newline="") as stream:
        print(repr(stream.read()))
