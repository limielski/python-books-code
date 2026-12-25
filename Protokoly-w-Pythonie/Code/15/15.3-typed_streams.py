from io import Reader, StringIO, Writer


def transfer(source: Reader[str], target: Writer[str]) -> int:
    header = source.read(8)
    if not isinstance(header, str):
        raise TypeError("Oczekiwano tekstu")
    written = target.write(header)
    if written != len(header):
        raise OSError("Zapisano niepełny nagłówek")
    return written


source = StringIO("S1,22.0\n")
target = StringIO()
written = transfer(source, target)
if written != 8 or target.getvalue() != "S1,22.0\n":
    raise AssertionError("Niepoprawna kopia nagłówka")
print("Przepisano nagłówek")
