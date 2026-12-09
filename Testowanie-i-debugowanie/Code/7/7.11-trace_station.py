import argparse

from measurement_console import run_console
from sample_store import Sample, Station


def apply_requested_sample(station, request):
    try:
        station.apply(request)
    except ValueError as error:
        raise RuntimeError(f"Nie zastosowano próbki {request.name}") from error


def foreign_sample():
    station = Station(60)
    station.store(Sample("K-1", 30))
    apply_requested_sample(station, Sample("K-1", 30))


def debug_session(emit=print):
    commands = iter(["wyjdź", "pobierz", "stan", "kalibruj", "wyjdź"])

    def read(_prompt):
        command = next(commands)
        if command == "wyjdź":
            breakpoint()
        return command

    return run_console(read=read, emit=emit)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--debug", action="store_true")
    args = parser.parse_args()
    if args.debug:
        debug_session()
    else:
        foreign_sample()
