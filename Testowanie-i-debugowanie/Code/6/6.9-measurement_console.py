import sys
from functools import wraps

from sample_store import Sample, Station


def run_console(*, read=input, emit=print, status=True, diagnostics=False):
    station = Station(50)
    while True:
        command = read("Polecenie> ").strip()
        if command == "kalibruj":
            station.calibrate()
            emit("Skalibrowano")
        elif command == "pobierz":
            if station.samples:
                emit("Próbka już pobrana")
            elif station.store(Sample("K-1", 30)):
                emit("Pobrano próbkę")
        elif command == "stan":
            if status:
                emit(f"Poziom: {station.level}, próbki: {len(station.samples)}")
            else:
                emit("Status wyłączony")
        elif command == "wyjdź":
            if station.ready:
                if diagnostics:
                    print("diagnostyka: gotowość potwierdzona", file=sys.stderr)
                emit("Zakończono")
                return station
            emit("Najpierw kalibracja")
        else:
            emit("Nieznane polecenie")


def with_log(action, *, write_log):
    @wraps(action)
    def logged(**kwargs):
        write_log("START")
        result = action(**kwargs)
        write_log("KONIEC")
        return result

    return logged
