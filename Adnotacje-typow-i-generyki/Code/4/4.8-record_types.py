class Record:
    pass

class Measurement(Record):
    pass

def identity_record(value: Record) -> Record:
    return value

def make_measurement() -> Measurement:
    return Measurement()
