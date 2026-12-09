from pathlib import Path
from tempfile import TemporaryDirectory


def backup(source, target):
    data = source.read_bytes()
    with target.open("xb") as stream:
        stream.write(data)


with TemporaryDirectory() as directory:
    target = Path(directory) / "stan.json"
    saved = Path(directory) / "stan.bak"
    old = b'{"count": 4}\n'
    target.write_bytes(old)
    backup(target, saved)
    try:
        with target.open("wb") as stream:
            stream.write(b'{"count":')
            raise OSError("Kontrolowane przerwanie")
    except OSError:
        print(target.read_bytes() != old, saved.read_bytes() == old)

    try:
        backup(target, saved)
    except FileExistsError:
        print(saved.read_bytes() == old)
