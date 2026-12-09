import codecs
from collections.abc import Iterable, Iterator
from dataclasses import dataclass


ENCODINGS = ("utf-8", "utf-16-le", "utf-16-be", "utf-32-le", "utf-32-be")


@dataclass(frozen=True)
class Segment:
    character: str
    start: int
    end: int
    data: bytes


def representations(text: str) -> dict[str, bytes]:
    return {encoding: text.encode(encoding) for encoding in ENCODINGS}


def utf8_segments(text: str) -> Iterator[Segment]:
    start = 0
    for character in text:
        data = character.encode("utf-8")
        end = start + len(data)
        yield Segment(character, start, end, data)
        start = end


def incremental_text(chunks: Iterable[bytes]) -> Iterator[str]:
    decoder = codecs.getincrementaldecoder("utf-8")(errors="strict")
    for chunk in chunks:
        text = decoder.decode(chunk)
        if text:
            yield text
    tail = decoder.decode(b"", final=True)
    if tail:
        yield tail
