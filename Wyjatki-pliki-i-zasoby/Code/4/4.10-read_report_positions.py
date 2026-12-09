from pathlib import Path
from tempfile import TemporaryDirectory


with TemporaryDirectory() as directory:
    root = Path(directory)
    (root / "rano").mkdir()
    (root / "wieczor").mkdir()
    morning = root / "rano" / "raport.txt"
    evening = root / "wieczor" / "raport.txt"
    text = "Odczyt: żółty\nStan: 4\n"
    with morning.open("w", encoding="utf-8", newline="\n") as stream:
        stream.writelines(["Odczyt: żółty\n", "Stan: 4\n"])
    evening.write_bytes(b"Stan: 8\n")
    with morning.open(encoding="utf-8", newline="") as stream:
        first = stream.readline()
        checkpoint = stream.tell()
        rest = stream.readlines()
        stream.seek(checkpoint)
        print(list(stream) == rest)
    print(first + "".join(rest) == text)
    print(morning.read_bytes() == text.encode("utf-8"))
    print(morning.read_bytes() != evening.read_bytes())
