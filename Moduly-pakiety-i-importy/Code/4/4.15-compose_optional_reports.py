def present(
    group, station_requested=False, group_requested=False, *, write=print
):
    write(f"Start: {len(group.members())}")
    if station_requested:
        from .raport_stanowiska import report as station_report
        write(station_report(group.members()[0]))
    if group_requested:
        from .raport_zespolu import report as group_report
        write(group_report(group))
    return group
