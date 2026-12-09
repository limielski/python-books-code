from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    path = Path(directory) / "bad.txt"
    path.write_bytes(b"\xff")
    try:
        with path.open("r", encoding="utf-8",
                       errors="strict") as stream:
            print(stream.read())
    except UnicodeDecodeError:
        print("Plik nie spełnia kontraktu UTF-8")
