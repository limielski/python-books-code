from meter_status import Meter, MeterStatus


def run_console(*, input_fn=input, output_fn=print):
    meter = Meter()
    status = MeterStatus(meter)
    while True:
        command = input_fn("Polecenie> ")
        match command:
            case "kalibruj":
                meter.ready = True
                output_fn("Skalibrowano")
            case "zapisz":
                if not status.ready:
                    output_fn("Najpierw kalibracja")
                elif status.reading is not None:
                    output_fn("Pomiar już zapisano")
                else:
                    meter.reading = 42
                    output_fn("Zapisano pomiar")
            case "stan":
                output_fn(f"Gotowość: {status.ready}, pomiar: {status.reading}")
            case "koniec":
                output_fn("Zakończono")
                return meter
            case _:
                output_fn("Nieznane polecenie")
