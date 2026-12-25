import runpy
from pathlib import Path


source = runpy.run_path(str(Path(__file__).with_name("7.2-command_registry.py")))
registry = source["CommandRegistry"]()
other = source["CommandRegistry"]()
meter = source["Meter"]()
registry.register("show", meter.report)


def expect(error_type, operation):
    try:
        operation()
    except error_type:
        return
    raise AssertionError(f"Oczekiwano {error_type.__name__}")


def counters(expected):
    actual = meter.entries, meter.reads
    if actual != expected:
        raise AssertionError(f"Liczniki {actual}, oczekiwano {expected}")
    return actual


expect(KeyError, lambda: registry.invoke("reset"))
expect(TypeError, lambda: registry.invoke("show", digits=2))
entries, reads = counters((0, 0))
print(f"Błędny kształt: {entries} wejść i {reads} odczytów.")
expect(ValueError, lambda: registry.register("show", lambda: "nadpisanie"))
expect(TypeError, lambda: registry.register("wrong", 42))
expect(ValueError, lambda: registry.register("", meter.report))
expect(ValueError, lambda: registry.register("builtin", iter))
if registry.names() != ("show",) or other.names():
    raise AssertionError("Niewłaściwa zawartość rejestrów")

expect(TypeError, lambda: registry.invoke("show", precision="dwa"))
bad_entries, bad_reads = counters((1, 0))
result = registry.invoke("show", precision=0)
if result != "12 V":
    raise AssertionError("Niepoprawny raport")
entries, reads = counters((2, 1))
print(f"Błędna wartość: {bad_entries} wejście i {bad_reads} odczytów; "
      f"po poprawnej próbie: {entries} wejścia i {reads} odczyt.")
