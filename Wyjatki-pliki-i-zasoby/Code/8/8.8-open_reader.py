import os
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    target = Path(folder) / "state"
    candidate = Path(folder) / "candidate"
    target.write_bytes(b"old")
    candidate.write_bytes(b"new")
    with open(target, "rb") as reader:
        os.replace(candidate, target)
        print("Open reader:", reader.read())
        print("New reader:", target.read_bytes())
