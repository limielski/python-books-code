import sys

from sample_store import Sample, Station


def receive_sample(station, emit):
    if station.samples:
        emit("Próbka już pobrana")
    elif station.store(Sample("K-1", 30)):
        emit("Pobrano próbkę")


def show_status(station, enabled, emit):
    if enabled:
        emit(f"Poziom: {station.level}, próbki: {len(station.samples)}")
    else:
        emit("Status wyłączony")


def can_close(station, emit, diagnostics):
    if not station.ready:
        emit("Najpierw kalibracja")
        return False
    if diagnostics:
        print("diagnostyka: gotowość potwierdzona", file=sys.stderr)
    emit("Zakończono")
    return True


def run_console(*, read=input, emit=print, status=True, diagnostics=False):
    station = Station(50)
    while True:
        command = read("Polecenie> ").strip()
        match command:
            case "kalibruj":
                station.calibrate()
                emit("Skalibrowano")
            case "pobierz":
                receive_sample(station, emit)
            case "stan":
                show_status(station, status, emit)
            case "wyjdź":
                if can_close(station, emit, diagnostics):
                    return station
            case _:
                emit("Nieznane polecenie")
