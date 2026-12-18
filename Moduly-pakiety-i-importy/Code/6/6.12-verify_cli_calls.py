from contextlib import redirect_stdout
from io import StringIO
import sys

from t7r03_service.cli import main
from t7r03_service.serwis import start

if not __debug__:
    raise SystemExit("Uruchom bez -O i -OO")

def capture(action):
    stdout = StringIO()
    with redirect_stdout(stdout):
        value = action()
    return value, stdout.getvalue().splitlines()

assert "t7r03_service.raport_stanowiska" not in sys.modules
first_code, first_log = capture(lambda: main(["--station"]))
second_code, second_log = capture(lambda: main([]))
assert first_code == second_code == 0
assert first_log == [
    "Start: 2",
    "Załadowano raport stanowiska",
    "Stanowisko: A: 40",
]
assert second_log == ["Start: 2"]
assert "t7r03_service.raport_stanowiska" in sys.modules
assert "t7r03_service.raport_zespolu" not in sys.modules

first, _ = capture(start)
second, _ = capture(start)
assert first.members()[0] is not second.members()[0]
accepted = first.members()[0].accept_charge(15)
assert accepted and second.members()[0].charge == 40
print("Pamięć importów i wybór operacji zachowują się niezależnie")
