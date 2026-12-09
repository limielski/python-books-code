from .model import Station, StationGroup

def create_group(entries=(("A", 40), ("B", 40))):
    group = StationGroup()
    for label, charge in entries:
        group.add(Station(label, charge))
    return group
