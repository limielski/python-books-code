import os
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    target = Path(folder) / "state"
    for stage in ("before", "after"):
        target.write_bytes(b"old")
        try:
            with TemporaryDirectory(dir=target.parent) as work:
                candidate = Path(work) / "candidate"
                candidate.write_bytes(b"new")
                if stage == "before":
                    raise OSError("before replace")
                os.replace(candidate, target)
                raise OSError("after replace")
        except OSError:
            print(stage, target.read_bytes())
        print("Clean:", list(Path(folder).iterdir()) == [target])
