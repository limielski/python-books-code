from pathlib import Path


def read_log(path: Path, *, preserve_endings: bool = False) -> str:
    newline = "" if preserve_endings else None
    return path.read_text(encoding="utf-8", errors="strict", newline=newline)


def copy_bytes(source: Path, target: Path, chunk_size: int = 64 * 1024) -> int:
    if type(chunk_size) is not int:
        raise TypeError("rozmiar porcji musi być liczbą całkowitą")
    if chunk_size <= 0:
        raise ValueError("rozmiar porcji musi być dodatni")

    copied = 0
    with source.open("rb") as incoming, target.open("xb") as outgoing:
        while chunk := incoming.read(chunk_size):
            copied += outgoing.write(chunk)
    return copied
