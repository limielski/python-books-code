import os
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "candidate"
    with open(path, "wb") as file:
        file.write(b"new")
        file.flush()
        print("After flush:", path.read_bytes())
        os.fsync(file.fileno())
        print("Sync returned")
    print("Closed:", file.closed)
