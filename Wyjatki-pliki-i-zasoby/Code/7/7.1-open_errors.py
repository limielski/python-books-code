import errno
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "empty").touch()
    for path in (root / "absent", root, root / "empty"):
        try:
            with open(path, encoding="utf-8") as file:
                text = file.read()
        except OSError as error:
            print(type(error).__name__,
                  errno.errorcode.get(error.errno))
        else:
            print("Read:", repr(text))
