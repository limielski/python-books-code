from .fabryka import create_group
from .raporty import present

def start(station_requested=False, group_requested=False, *, write=print):
    group = create_group()
    return present(group, station_requested, group_requested, write=write)
