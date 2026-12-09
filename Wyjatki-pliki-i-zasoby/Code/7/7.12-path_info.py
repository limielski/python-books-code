import sys
from pathlib import Path
from tempfile import TemporaryDirectory


with TemporaryDirectory() as directory:
    path = Path(directory) / "wejscie"
    path.write_text("zapis", encoding="utf-8")
    print("Na początku:", path.is_file(), path.is_dir())

    if sys.version_info >= (3, 14):
        info = path.info
        print("Pierwsze sprawdzenie info:", info.is_file())

    path.unlink()
    path.mkdir()

    if sys.version_info >= (3, 14):
        print("Z pamięci:", info.is_file())
        print("Info nowego obiektu:", Path(path).info.is_file())

    print("Teraz:", path.is_file(), path.is_dir())
