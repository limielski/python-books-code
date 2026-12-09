from dataclasses import dataclass, field

calls = []


def new_list():
    calls.append("utworzono listę")
    return []


@dataclass
class Buffer:
    readings: list[int] = field(default_factory=new_list)
    errors: list[str] = field(init=False, default_factory=new_list)


first = Buffer()
second = Buffer(readings=[5])
first.readings.append(3)
first.errors.append("brak próbki")
assert len(calls) == 3
assert first.readings == [3] and second.readings == [5]
assert first.errors is not second.errors and not second.errors
print("Wywołania fabryki:", len(calls))
print(first.readings, second.readings)
