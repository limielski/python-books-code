from pathlib import Path
from tempfile import TemporaryDirectory


def save_report(path, text):
    if not isinstance(text, str):
        raise TypeError("Raport musi być napisem")
    stream = path.open("w", encoding="utf-8", newline="\n")
    try:
        return stream.write(text)
    finally:
        stream.close()


with TemporaryDirectory() as directory:
    path = Path(directory) / "raport.txt"
    stock = {"A": 0, "B": 6}
    report = f"Zakończono transfer: {stock['A']} / {stock['B']}\n"
    written = save_report(path, report)
    print(path.read_bytes() == report.encode("utf-8"))
    print(written, len(report), len(path.read_bytes()), stock)
    save_report(path, "Koniec\n")
    print(path.read_bytes() == b"Koniec\n")
    save_report(path, "")
    print(path.read_bytes() == b"")
