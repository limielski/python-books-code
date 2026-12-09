import zespol
from stanowisko import Station
from wklad import ChargePack

make_group = zespol.make_group
assert zespol.Station is Station


def main():
    group = make_group()
    selected, second = group.members()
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
    assert not repeated and group.members() == (selected, second)
    print("Powtórne dodanie:", repeated, len(group.members()))

    fresh = make_group()
    assert fresh.members()[0] is not selected
    print("Raport:", group.reports())
    print("Świeży skład:", fresh.reports())


if __name__ == "__main__":
    main()
