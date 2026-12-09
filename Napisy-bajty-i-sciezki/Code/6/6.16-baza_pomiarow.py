from os import PathLike
from pathlib import Path


def sample_path(base: str | PathLike[str]) -> Path:
    directory = Path(base)
    if not directory.is_absolute():
        raise ValueError("katalog bazowy musi być bezwzględny")
    return directory / "dane" / "proba.bin"


def write_sample(base: str | PathLike[str], data: bytes) -> None:
    target = sample_path(base)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as stream:
        stream.write(data)


def read_sample(base: str | PathLike[str]) -> bytes:
    return sample_path(base).read_bytes()
