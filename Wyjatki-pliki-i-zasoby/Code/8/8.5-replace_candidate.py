import os
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    target = Path(folder) / "state"
    target.write_bytes(b"old")
    with TemporaryDirectory(dir=target.parent) as work:
        candidate = Path(work) / "candidate"
        candidate.write_bytes(b"new")
        print("Before:", target.read_bytes())
        os.replace(candidate, target)
        print("After:", target.read_bytes())
        print("Candidate exists:", candidate.exists())
    print("Clean:", list(Path(folder).iterdir()) == [target])
