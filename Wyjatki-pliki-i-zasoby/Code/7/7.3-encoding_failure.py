from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "data.json"
    path.write_bytes(b'{"name": "\xff"}')
    try:
        with open(path, encoding="utf-8") as file:
            text = file.read()
    except UnicodeDecodeError as error:
        print("Encoding:", error.encoding)
        print("Bytes:", error.object[error.start:error.end])
        print("Closed:", file.closed)
    print("Unchanged:", path.read_bytes() == b'{"name": "\xff"}')
