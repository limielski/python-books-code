from collections.abc import Callable, Generator, Iterable, Iterator
from contextlib import closing, contextmanager
from pathlib import Path
from typing import TextIO

type TextOpener = Callable[[Path], TextIO]


def open_text(path: Path) -> TextIO:
    return path.open(encoding="utf-8")


def iter_lines(
    path: Path, opener: TextOpener = open_text
) -> Generator[str, None, None]:
    with opener(path) as stream:
        for line in stream:
            yield line.removesuffix("\n")


def iter_warnings(lines: Iterable[str]) -> Generator[str, None, None]:
    for line in lines:
        if line.startswith("WARN:"):
            yield line


@contextmanager
def open_warning_review(
    path: Path, opener: TextOpener = open_text
) -> Iterator[Iterator[str]]:
    with closing(iter_lines(path, opener)) as lines:
        with closing(iter_warnings(lines)) as warnings:
            yield warnings
