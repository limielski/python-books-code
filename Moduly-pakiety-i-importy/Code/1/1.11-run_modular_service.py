import zespol
from stanowisko import Station
from wklad import ChargePack

if not __debug__:
    raise SystemExit("Uruchom bez -O i -OO")

make_group = zespol.make_group
assert zespol.Station is Station


def main():
    group = make_group()
    members = group.members()
    selected = members[0]
    assert group.lowest_charge() is selected
    print("Remis:", group.lowest_charge().label)

    pack = ChargePack(15)
    full = Station("X", 90)
    refused = pack.use_on(full)
    assert not refused and full.charge == 90 and not pack.used
    print("Odmowa:", refused, full.charge, pack.used)

    accepted = pack.use_on(selected)
    retry = pack.use_on(selected)
    assert accepted and not retry
    print("Zużycie:", accepted, selected.charge, retry)

    repeated = group.add(selected)
    assert not repeated and group.members() == members
    print("Powtórne dodanie:", repeated, len(group.members()))

    fresh = make_group()
    new_members = fresh.members()
    assert len(new_members) == len(members)
    for index, station in enumerate(members):
        assert new_members[index] is not station
    print("Raport:", group.reports())
    print("Świeży skład:", fresh.reports())


if __name__ == "__main__":
    main()
