from inspect import getattr_static


class CompactGauge:
    __slots__ = ("value",)


gauge = CompactGauge()
MISSING = object()
descriptor = vars(CompactGauge)["value"]

assert getattr_static(gauge, "value", MISSING) is descriptor
assert getattr(gauge, "value", MISSING) is MISSING
gauge.value = None
assert getattr(gauge, "value", MISSING) is None
assert getattr_static(gauge, "value", MISSING) is descriptor
del gauge.value
assert getattr(gauge, "value", MISSING) is MISSING
assert getattr_static(gauge, "value", MISSING) is descriptor
assert getattr_static(gauge, "absent", MISSING) is MISSING
print("Deklaracja slotu jest dostępna przed zapisem i po usunięciu")
