class Record:
    pass

class Measurement(Record):
    pass

def add_record(records: list[Record]) -> None:
    records.append(Record())

measurements: list[Measurement] = [Measurement()]
add_record(measurements)
