from pathlib import Path
from tempfile import TemporaryDirectory


def write_report(stream):
    stream.write("Liczba odczytów: 15\n")
    raise ValueError("Niepoprawny odczyt")


with TemporaryDirectory() as directory:
    report = Path(directory) / "report.txt"
    stream = report.open("w", encoding="utf-8")
    try:
        try:
            write_report(stream)
        finally:
            stream.close()
    except ValueError:
        assert stream.closed
        print("Plik zamknięty mimo błędu")
