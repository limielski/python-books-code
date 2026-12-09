import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile, TemporaryDirectory


def save(path, count, replace=os.replace):
    if type(count) is not int or count < 0:
        raise ValueError("Licznik musi być nieujemną liczbą całkowitą")
    payload = (json.dumps({"count": count}) + "\n").encode("utf-8")
    with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        candidate = Path(stream.name)
        try:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
            stream.close()
            replace(candidate, path)
        finally:
            candidate.unlink(missing_ok=True)


with TemporaryDirectory() as directory:
    root = Path(directory)
    path = root / "stan.json"
    old = b'{"count": 4}\n'
    path.write_bytes(old)

    def refuse(source, target):
        print(json.loads(source.read_bytes()) == {"count": 8})
        print(target.read_bytes() == old)
        raise OSError("Zatrzymano przed zastąpieniem")

    try:
        save(path, 8, refuse)
    except OSError:
        print(path.read_bytes() == old, list(root.iterdir()) == [path])

    def fail_after(source, target):
        os.replace(source, target)
        raise OSError("Zatrzymano po zastąpieniu")

    try:
        save(path, 7, fail_after)
    except OSError:
        print(json.loads(path.read_bytes()) == {"count": 7},
              list(root.iterdir()) == [path])

    save(path, 8)
    print(json.loads(path.read_bytes()) == {"count": 8})
