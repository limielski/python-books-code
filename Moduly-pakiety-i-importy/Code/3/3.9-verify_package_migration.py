from contextlib import redirect_stdout
from io import StringIO
import sys


if not __debug__:
    raise SystemExit("Uruchom bez -O i -OO")

startup = StringIO()
with redirect_stdout(startup):
    import stary_start
    import nowy_start
assert startup.getvalue() == ""


def observe(start, report):
    log = StringIO()
    with redirect_stdout(log):
        group = start(report)
    return group, log.getvalue()


old, old_plain = observe(stary_start.main, False)
new, new_plain = observe(nowy_start.main, False)
assert old_plain == new_plain == "Start: 2\n"
assert "raport" not in sys.modules
assert "t7r03_service.raport" not in sys.modules
assert new.reports() == old.reports() == ["A: 40", "B: 40"]

old_reported, old_full = observe(stary_start.main, True)
new_reported, new_full = observe(nowy_start.main, True)
assert old_full == new_full == (
    "Start: 2\nZaładowano moduł raportu\nA: 40 | B: 40\n"
)
assert "raport" in sys.modules
assert "t7r03_service.raport" in sys.modules
assert new_reported.reports() == old_reported.reports() == new.reports()
assert new_reported.members()[0] is not new.members()[0]

old_station = old.members()[0]
new_station = new.members()[0]
assert type(old_station).__name__ == type(new_station).__name__
assert type(old_station) is not type(new_station)
print(
    "Ta sama nazwa klasy, odrębne definicje:",
    type(old_station) is not type(new_station),
)
before = new.members()
try:
    new.add(old_station)
except TypeError as error:
    print("Odmowa mieszania:", type(error).__name__)
else:
    raise AssertionError("Rejestr nie odrzucił starej instancji")
assert new.members() == before

from t7r03_service.model.wklad import ChargePack

expected_index = 0
selected = new.lowest_charge()
assert selected is new.members()[expected_index]
initial = selected.charge
other = new_reported.members()[expected_index]
assert other is not selected and other.charge == initial
pack = ChargePack(15)
accepted = pack.use_on(selected)
retried = pack.use_on(selected)
assert accepted and not retried
assert selected.charge == initial + 15
assert other.charge == initial
print("Sprawdzono migrację, raport opcjonalny i stan mierników")
