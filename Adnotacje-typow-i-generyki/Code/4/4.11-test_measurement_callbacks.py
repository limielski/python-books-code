from collections.abc import Callable, Iterator
from typing import cast

import pytest

from measurement_callbacks import announced, choose_level, first_satisfying
from sample_lookup import Sample


def test_callback_runs_after_decision() -> None:
    log: list[tuple[str, int]] = []

    def policy(available: int) -> int:
        log.append(("polityka", available))
        return 2

    def callback(result: int) -> None:
        log.append(("odbiorca", result))

    assert choose_level(5, policy, callback) == 2
    assert log == [("polityka", 5), ("odbiorca", 2)]


def test_bad_policy_result_or_signature_does_not_notify() -> None:
    notices: list[int] = []
    with pytest.raises(ValueError, match="poza dziedziną"):
        choose_level(5, lambda _: 6, notices.append)

    wrong = cast(Callable[[int], int], lambda: 2)
    with pytest.raises(TypeError):
        choose_level(5, wrong, notices.append)
    assert notices == []


def test_first_match_stops_reading_and_callback_errors_propagate() -> None:
    first, second = Sample("A", 0), Sample("B", 2)

    def inputs() -> Iterator[Sample]:
        yield first
        yield second
        raise AssertionError("zebrano za dużo próbek")

    assert first_satisfying(inputs(), lambda sample: sample.value == 2) is second
    with pytest.raises(OSError, match="odbiornik"):
        def fail(_: int) -> None:
            raise OSError("odbiornik")

        choose_level(5, lambda _: 2, fail)


def test_paramspec_wrapper_preserves_keyword_only_argument() -> None:
    events: list[str] = []

    def calibrate(value: int, *, offset: int) -> int:
        return value + offset

    traced = announced(calibrate, lambda: events.append("START"))
    assert traced(40, offset=2) == 42
    assert events == ["START"]


def test_policy_result_and_limits() -> None:
    calls: list[int] = []
    with pytest.raises(ValueError):
        choose_level(5, lambda n: True, calls.append)
    with pytest.raises(ValueError):
        choose_level(5, lambda n: -1, calls.append)
    with pytest.raises(TypeError):
        choose_level(True, lambda n: 0, calls.append)
    assert calls == []
    assert choose_level(0, lambda n: 0, calls.append) == 0
    assert choose_level(5, lambda n: n, calls.append) == 5
    assert calls == [0, 5]


def test_predicate_sees_a_zero_reading() -> None:
    item = Sample("X", 0)
    assert first_satisfying([item], lambda s: True) is item
    assert first_satisfying([item], lambda s: False) is None
    error = OSError("odmowa")

    def fail(sample: Sample) -> bool:
        raise error

    with pytest.raises(OSError) as caught:
        first_satisfying([item], fail)
    assert caught.value is error


def test_begin_precedes_the_call() -> None:
    events: list[str] = []

    def calibrate(value: int, *, offset: int) -> int:
        events.append("praca")
        return value + offset

    run = announced(calibrate, lambda: events.append("start"))
    result = run(40, offset=2)
    assert result == 42
    assert events == ["start", "praca"]
