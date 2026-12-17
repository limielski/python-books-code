from copy import copy
from pickle import PicklingError, dumps, loads


class Meter:
    def status(self):
        return "gotowy"


class TemperatureMeter(Meter):
    def base_view(self):
        return super()


meter = TemperatureMeter()
view = meter.base_view()
copied = copy(view)
print(
    "Kopia:", type(copied).__name__, getattr(copied, "__self__", None) is meter
)

try:
    restored = loads(dumps(view))
except PicklingError as error:
    print("Odtworzenie:", type(error).__name__)
else:
    print("Odtworzenie:", type(restored).__name__, restored.status(),
          restored.__self__ is meter)

fresh = meter.base_view()
print("Nowy obiekt super:", type(fresh).__name__, fresh.__self__ is meter)
