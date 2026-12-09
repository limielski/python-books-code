from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    path = Path(directory) / "pomiar.txt"
    path.write_bytes(b"123")
    text = path.read_text(encoding="utf-8")
    print(text)
    print(path.stat().st_size == 4)
