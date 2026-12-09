import shutil
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    source = Path(folder) / "state"
    target = Path(folder) / "copy"
    source.write_bytes(b"old")
    target.write_bytes(b"previous")
    if sys.version_info >= (3, 14):
        result = source.copy(target)
        print("Path.copy")
    else:
        result = Path(shutil.copyfile(source, target))
        print("shutil.copyfile")
    print("Target:", result == target)
    source.write_bytes(b"new")
    print("Copy:", target.read_bytes())
