import os
import stat
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    parent = Path(folder) / "saves"
    leaf = parent / "training"
    previous = os.umask(0o022)
    try:
        if sys.version_info >= (3, 15):
            leaf.mkdir(mode=0o700, parents=True,
                       parent_mode=0o750)
            print("parent_mode")
        else:
            parent.mkdir(mode=0o750)
            leaf.mkdir(mode=0o700)
            print("separate mkdir")
        for path in (parent, leaf):
            print(oct(stat.S_IMODE(path.stat().st_mode)))
    finally:
        os.umask(previous)
