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


expect(KeyError, lambda: registry.invoke("reset"))
expect(TypeError, lambda: registry.invoke("show", digits=2))
assert meter.entries == meter.reads == 0
expect(ValueError, lambda: registry.register("show", lambda: "nadpisanie"))
expect(TypeError, lambda: registry.register("wrong", 42))
expect(ValueError, lambda: registry.register("", meter.report))
expect(ValueError, lambda: registry.register("builtin", iter))
assert registry.names() == ("show",)
assert not other.names()

expect(TypeError, lambda: registry.invoke("show", precision="dwa"))
assert (meter.entries, meter.reads) == (1, 0)
assert registry.invoke("show", precision=0) == "12 V"
assert (meter.entries, meter.reads) == (2, 1)
print("Błędny kształt: 0 wejść i 0 odczytów.")
print("Błędna wartość: 1 wejście i 0 odczytów; po poprawnej próbie: 2 wejścia i 1 odczyt.")
