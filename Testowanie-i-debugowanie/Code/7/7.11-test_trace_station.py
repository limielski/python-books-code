import traceback

import pytest

from sample_store import Sample, Station
from trace_station import apply_requested_sample, debug_session


def test_traceback_keeps_cause_frames_and_station_state():
    station = Station(60)
    owned = Sample("K-1", 30)
    station.store(owned)

    with pytest.raises(RuntimeError, match="Nie zastosowano próbki") as caught:
        apply_requested_sample(station, Sample("K-1", 30))

    error = caught.value
    cause = error.__cause__
    assert isinstance(cause, ValueError)
    frames = traceback.extract_tb(error.__traceback__)
    assert frames[-1].name == "apply_requested_sample"
    assert traceback.extract_tb(cause.__traceback__)[-1].name == "apply"
    assert station.level == 60 and len(station.samples) == 1
    assert station.samples[0] is owned


def test_two_breakpoints_without_an_interactive_session(monkeypatch):
    visits = []
    screen = []

    def record_visit():
        visits.append(len(screen))

    monkeypatch.setattr("builtins.breakpoint", record_visit)

    station = debug_session(emit=screen.append)

    assert visits == [0, 4]
    assert screen == [
        "Najpierw kalibracja", "Pobrano próbkę", "Poziom: 50, próbki: 1",
        "Skalibrowano", "Zakończono",
    ]
    assert station.ready
