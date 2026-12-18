from contextlib import redirect_stdout
from io import StringIO
import sys

from stanowisko import Station as OldStation
from t7r03_service.fabryka import create_group
from t7r03_service.model import ChargePack
from t7r03_service.raporty import present

if not __debug__:
    raise SystemExit("Uruchom bez -O i -OO")

assert "t7r03_service.serwis" not in sys.modules
assert "t7r03_service.raport_stanowiska" not in sys.modules
assert "t7r03_service.raport_zespolu" not in sys.modules

group = create_group()
fresh = create_group()
members = group.members()
before = group.reports()

lines = []
markers = StringIO()
with redirect_stdout(markers):
    reported = present(group, True, True, write=lines.append)
assert reported is group
assert group.members() == members and group.reports() == before
assert lines == ["Start: 2", "Stanowisko: A: 40", "Zespół: A: 40 | B: 40"]
assert markers.getvalue().splitlines() == [
    "Załadowano raport stanowiska", "Załadowano raport zespołu",
]

try:
    group.add(OldStation("X", 70))
except TypeError:
    pass
else:
    raise AssertionError("Rejestr przyjął obiekt z obcej definicji")
assert group.members() == members

pack = ChargePack(15)
accepted = pack.use_on(members[0])
assert accepted and members[0].charge == 55
assert fresh.members()[0].charge == 40
print("Sprawdzono graf, raporty i odrębny stan")
