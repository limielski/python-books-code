from collections.abc import Callable
from typing import cast

import pytest

from measurement_callbacks import announced, choose_level, first_satisfying
from sample_lookup import Sample


def test_callback_runs_after_decision():
    log: list[tuple[str, int]] = []

    def policy(available: int) -> int:
        log.append(("polityka", available))
        return 2

    def callback(result: int) -> None:
        log.append(("odbiorca", result))

    assert choose_level(5, policy, callback) == 2
    assert log == [("polityka", 5), ("odbiorca", 2)]


def test_bad_policy_result_or_signature_does_not_notify():
    notices: list[int] = []
    with pytest.raises(ValueError, match="poza dziedziną"):
        choose_level(5, lambda _: 6, notices.append)

    wrong = cast(Callable[[int], int], lambda: 2)
    with pytest.raises(TypeError):
        choose_level(5, wrong, notices.append)
    assert notices == []


def test_first_match_stops_reading_and_callback_errors_propagate():
    first, second = Sample("A", 0), Sample("B", 2)

    def inputs():
        yield first
        yield second
        raise AssertionError("zebrano za dużo próbek")

    assert first_satisfying(inputs(), lambda sample: sample.value == 2) is second
    with pytest.raises(OSError, match="odbiornik"):
        def fail(_: int) -> None:
            raise OSError("odbiornik")

        choose_level(5, lambda _: 2, fail)


def test_paramspec_wrapper_preserves_keyword_only_argument():
    events: list[str] = []

    def calibrate(value: int, *, offset: int) -> int:
        return value + offset

    traced = announced(calibrate, lambda: events.append("START"))
    assert traced(40, offset=2) == 42
    assert events == ["START"]
