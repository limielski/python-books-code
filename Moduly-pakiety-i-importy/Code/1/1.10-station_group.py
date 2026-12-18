from stanowisko import Station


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
