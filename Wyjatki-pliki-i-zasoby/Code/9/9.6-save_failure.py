import os
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "state.txt"
    candidate = Path(folder) / "candidate.txt"
    for after in (False, True):
        path.write_text("old", encoding="utf-8")
        candidate.write_text("new", encoding="utf-8")
        try:
            if after:
                os.replace(candidate, path)
            raise OSError("training failure")
        except OSError:
            print("After replace:", after)
            print("Content:", path.read_text(encoding="utf-8"))
