def record(value, readings=None):
    if readings is None:
        readings = []
    readings.append(value)
    return readings


implicit = record(3)
explicit_none = record(3, None)
empty = []
existing = [1]
returned_empty = record(3, empty)
returned_existing = record(3, existing)
fresh = record(3)

shared = implicit is explicit_none or implicit is fresh or explicit_none is fresh
print("Równe wyniki:", implicit == explicit_none == fresh)
print("Wspólna lista:", shared)
print("Pusta lista zachowała tożsamość:", returned_empty is empty)
print("Niepusta lista zachowała tożsamość:", returned_existing is existing)
print("Dzienniki:", empty, existing, fresh)
