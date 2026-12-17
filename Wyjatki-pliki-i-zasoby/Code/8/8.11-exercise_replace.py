import os
from pathlib import Path
from tempfile import TemporaryDirectory


def save_text(path, text):
    data = text.encode("utf-8")
    with TemporaryDirectory(dir=path.parent) as work:
        candidate = Path(work) / "candidate"
        candidate.write_bytes(data)
        os.replace(candidate, path)


with TemporaryDirectory() as folder:
    path = Path(folder) / "report"
    save_text(path, "old")
    try:
        save_text(path, chr(0xD800))
    except UnicodeEncodeError:
        print("Preserved:", path.read_text(encoding="utf-8"))
    save_text(path, "new")
    print("Updated:", path.read_text(encoding="utf-8"))
    print("Clean:", list(Path(folder).iterdir()) == [path])
