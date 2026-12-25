import io
from typing import Protocol, runtime_checkable


@runtime_checkable
class TextSource(Protocol):
    def read(self, size: int = -1, /) -> str: ...


@runtime_checkable
class TextSink(Protocol):
    def write(self, data: str, /) -> int: ...


def copy_header(source: TextSource, target: TextSink) -> int:
    header = source.read(8)
    if not isinstance(header, str):
        raise TypeError("Oczekiwano tekstu")
    written = target.write(header)
    if written != len(header):
        raise OSError("Zapisano niepełny nagłówek")
    return written


class Header:
    def read(self, size: int = -1, /) -> str:
        text = "S1,22.0\n"
        return text if size < 0 else text[:size]


class IncompleteWriter:
    def write(self, data: str, /) -> int:
        return len(data) - 1


target = io.StringIO()
assert isinstance(Header(), TextSource)
size = copy_header(Header(), target)
if size != 8 or target.getvalue() != "S1,22.0\n":
    raise AssertionError("Niepoprawna kopia nagłówka")
assert isinstance(IncompleteWriter(), TextSink)
try:
    copy_header(Header(), IncompleteWriter())
except OSError as error:
    print(error)
else:
    raise AssertionError("Skrócony zapis został zaakceptowany")
