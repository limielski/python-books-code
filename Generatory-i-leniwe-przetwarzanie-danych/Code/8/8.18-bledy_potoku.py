from collections.abc import Callable, Iterable, Iterator


class StageError(RuntimeError):
    def __init__(self, stage: str, attempt: int) -> None:
        self.stage = stage
        self.attempt = attempt
        super().__init__(f"{stage}: próba {attempt}")


def guard_stage[T](stage: str, source: Iterable[T]) -> Iterator[T]:
    # Próba 0 oznacza, że nie udało się jeszcze utworzyć iteratora.
    try:
        cursor = iter(source)
    except StageError:
        raise
    except Exception as exc:
        raise StageError(stage, 0) from exc

    attempt = 1
    while True:
        try:
            item = next(cursor)
        except StopIteration:
            return
        except StageError:
            raise
        except Exception as exc:
            raise StageError(stage, attempt) from exc
        yield item
        attempt += 1


def selected[T](source: Iterable[T], keep: Callable[[T], bool]) -> Iterator[T]:
    for value in source:
        if keep(value):
            yield value


def diagnosed_review[T](
    source: Iterable[T],
    keep: Callable[[T], bool],
    render: Callable[[T], str],
) -> Iterator[str]:
    incoming = guard_stage("wejście", source)
    chosen = guard_stage("filtr", selected(incoming, keep))
    return guard_stage("format", (render(item) for item in chosen))
