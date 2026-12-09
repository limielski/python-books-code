from pathlib import Path
from tempfile import TemporaryDirectory


def write_parts(stream, parts):
    try:
        for part in parts:
            stream.write(part)
    finally:
        stream.close()


with TemporaryDirectory() as directory:
    path = Path(directory) / "raport.txt"
    stream = path.open("w", encoding="utf-8", newline="\n")
    try:
        write_parts(stream, ["Odczyt: 4\n", 12])
    except TypeError:
        print("Drugi fragment nie jest napisem")
    print(stream.closed)
    print(path.read_bytes() == b"Odczyt: 4\n")
