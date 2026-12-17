from pathlib import Path
from tempfile import TemporaryDirectory


def read_optional(path):
    try:
        stream = path.open(encoding="utf-8")
    except FileNotFoundError as error:
        return None, error
    else:
        with stream:
            return stream.read(), None


with TemporaryDirectory() as directory:
    root = Path(directory)
    path = root / "raport.txt"
    text, error = read_optional(path)
    print(text is None, type(error).__name__)
    path.write_bytes(b"")
    print(read_optional(path) == ("", None))
    path.write_bytes(bytes([255]))
    for candidate in (root, path):
        try:
            read_optional(candidate)
        except (IsADirectoryError, UnicodeDecodeError) as error:
            print(type(error).__name__)
    for policy in ("replace", "ignore"):
        print(policy, ascii(path.read_text(encoding="utf-8", errors=policy)))
