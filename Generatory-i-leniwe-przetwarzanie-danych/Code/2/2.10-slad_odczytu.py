from collections.abc import Callable, Iterable, Iterator


def format_readings(
    source: Iterable[int],
    render: Callable[[int], str],
    trace: list[str],
) -> Iterator[str]:
    for value in source:
        trace.append(f"przed {value}")
        result = render(value)
        trace.append(f"yield {value}")
        yield result
        trace.append(f"wznowienie {value}")
    trace.append("koniec")
