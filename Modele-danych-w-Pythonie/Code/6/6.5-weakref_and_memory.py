import gc
import sys
import tracemalloc
from dataclasses import dataclass
from weakref import ref


@dataclass
class PlainReading:
    value: int


@dataclass(slots=True, weakref_slot=True)
class CompactReading:
    value: int


def measure(klass, count):
    # Śledzenie obejmuje listę i nowe obiekty, bez tworzenia klas.
    gc.collect()
    tracemalloc.start()
    try:
        start, _ = tracemalloc.get_traced_memory()
        entries = [klass(42) for _ in range(count)]
        current, _ = tracemalloc.get_traced_memory()
        return len(entries), current - start
    finally:
        tracemalloc.stop()


reading = CompactReading(42)
reference = ref(reading)
if reference() is not reading:
    raise AssertionError("Brak odczytu tuż po utworzeniu")
alias = reading
del reading
gc.collect()
if reference() is not alias:
    raise AssertionError("Alias powinien utrzymywać obiekt przy życiu")
del alias
gc.collect()
observed = reference()
if observed is not None:
    raise AssertionError("Obiekt nadal żyje")
print("Po zwolnieniu odczytu referencja zwraca", observed)

if sys.argv[1:] == ["--memory"]:
    for klass in (PlainReading, CompactReading):
        count, allocated = measure(klass, 20_000)
        print(klass.__name__, count, allocated, "bajtów")
