from pathlib import Path
from tempfile import TemporaryDirectory


def write_report(path, parts):
    parts = list(parts)
    if not all(isinstance(part, str) for part in parts):
        raise TypeError("Każdy fragment musi być napisem")
    with path.open("w", encoding="utf-8", newline="\n") as stream:
        stream.writelines(parts)
    return stream.closed


with TemporaryDirectory() as directory:
    path = Path(directory) / "raport.txt"
    path.write_bytes(b"Poprzedni raport\n")
    try:
        write_report(path, ["Nowy raport\n", 7])
    except TypeError:
        print(path.read_bytes() == b"Poprzedni raport\n")
    print(write_report(path, ["Odczyt: 4\n"]))
    print(path.read_bytes() == b"Odczyt: 4\n")
