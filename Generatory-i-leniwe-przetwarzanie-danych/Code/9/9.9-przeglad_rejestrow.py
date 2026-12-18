from collections.abc import Callable, Generator, Iterable
from contextlib import closing
from dataclasses import dataclass
from pathlib import Path
from typing import Literal, TextIO


@dataclass(frozen=True)
class Event:
    source: str
    line: int
    text: str


@dataclass(frozen=True)
class Preview:
    items: tuple[str, ...]
    status: Literal["limit", "exhausted"]


class ReviewError(RuntimeError):
    def __init__(self, operation: str, source: str, line: int | None = None):
        self.operation = operation
        self.source = source
        self.line = line
        location = source if line is None else f"{source}:{line}"
        super().__init__(f"{operation} ({location})")


def open_text(path: Path) -> TextIO:
    return path.open(encoding="utf-8")


def file_events(
    path: Path, opener: Callable[[Path], TextIO] = open_text
) -> Generator[Event, None, None]:
    try:
        with opener(path) as stream:
            for number, line in enumerate(stream, 1):
                yield Event(str(path), number, line.removesuffix("\n"))
    except (OSError, UnicodeError) as exc:
        raise ReviewError("odczyt", str(path)) from exc


def combine(
    recorded: Iterable[Event],
    path: Path,
    opener: Callable[[Path], TextIO],
) -> Generator[Event, None, None]:
    # Klient nadal odpowiada za zamknięcie przekazanego źródła.
    for event in recorded:
        yield event
    yield from file_events(path, opener)


def retain(event: Event) -> bool:
    return event.text.startswith("WARN:")


def render(event: Event) -> str:
    return f"{event.source}:{event.line} {event.text}"


def preview(
    recorded: Iterable[Event],
    path: Path,
    limit: int,
    *,
    keep: Callable[[Event], bool] = retain,
    format_event: Callable[[Event], str] = render,
    opener: Callable[[Path], TextIO] = open_text,
) -> Preview:
    if type(limit) is not int:
        raise TypeError("limit musi być liczbą całkowitą")
    if limit < 0:
        raise ValueError("limit musi być nieujemny")
    if limit == 0:
        return Preview((), "limit")

    items: list[str] = []
    with closing(combine(recorded, path, opener)) as events:
        while len(items) < limit:
            try:
                event = next(events)
            except StopIteration:
                return Preview(tuple(items), "exhausted")
            except ReviewError:
                raise
            except Exception as exc:
                raise ReviewError("wejście", "rejestr przekazany") from exc

            try:
                accepted = keep(event)
            except Exception as exc:
                raise ReviewError("filtr", event.source, event.line) from exc
            if accepted:
                try:
                    items.append(format_event(event))
                except Exception as exc:
                    raise ReviewError(
                        "format", event.source, event.line
                    ) from exc
    return Preview(tuple(items), "limit")
