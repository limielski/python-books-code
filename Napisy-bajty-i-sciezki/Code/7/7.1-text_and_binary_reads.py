from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    path = Path(directory) / "proba.txt"
    path.write_bytes(bytes.fromhex("c4 85 0d 0a"))

    raw = path.read_bytes()
    text = path.read_text(encoding="utf-8")
    print(raw.hex(" "))
    print(repr(text))
    print(text.encode("utf-8").hex(" "))
    print(raw == text.encode("utf-8"))
