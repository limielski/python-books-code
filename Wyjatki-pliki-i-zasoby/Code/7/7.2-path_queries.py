from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    # Deliberately too long for a POSIX pathname component.
    path = Path(folder) / ("x" * 10000)
    try:
        print("exists:", path.exists())
    except OSError as error:
        print("exists:", type(error).__name__)
    try:
        path.stat()
    except OSError as error:
        print("stat:", type(error).__name__)
    try:
        with open(path, encoding="utf-8") as file:
            file.read()
    except OSError as error:
        print("open:", type(error).__name__)
