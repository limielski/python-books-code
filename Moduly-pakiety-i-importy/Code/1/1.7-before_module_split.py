class ChargePack:
    def __init__(self, units):
        if type(units) is not int:
            raise TypeError("Oczekiwano liczby całkowitej")
        if units <= 0:
            raise ValueError("Ładunek wkładu musi być dodatni")
        self.units = units
        self.used = False

    def use_on(self, station):
        if self.used or not station.accept_charge(self.units):
            return False
        self.used = True
        return True


class Station:
    def __init__(self, label, charge):
        if type(charge) is not int:
            raise TypeError("Oczekiwano liczby całkowitej")
        if not 0 <= charge <= 100:
            raise ValueError("Stan baterii musi być w zakresie 0–100")
        self.label = label
        self.charge = charge

    def accept_charge(self, units):
        if type(units) is not int:
            raise TypeError("Oczekiwano liczby całkowitej")
        if units < 0:
            raise ValueError("Dodatkowy ładunek nie może być ujemny")
        if self.charge + units > 100:
            return False
        self.charge += units
        return True

    def report(self):
        return f"{self.label}: {self.charge}"


class StationGroup:
    def __init__(self):
        self._stations = []

    def add(self, station):
        if not isinstance(station, Station):
            raise TypeError("Oczekiwano stanowiska")
        if any(known is station for known in self._stations):
            return False
        self._stations.append(station)
        return True

    def members(self):
        return tuple(self._stations)

    def reports(self):
        return [station.report() for station in self._stations]

    def lowest_charge(self):
        return min(
            self._stations,
            key=lambda station: station.charge,
            default=None,
        )


def make_group():
    group = StationGroup()
    group.add(Station("A", 40))
    group.add(Station("B", 40))
    return group


if not __debug__:
    raise SystemExit("Uruchom bez -O i -OO")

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
