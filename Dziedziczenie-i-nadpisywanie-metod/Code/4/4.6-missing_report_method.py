def collect_reports(devices):
    reports = []
    for device in devices:
        reports.append(device.report())
    return reports


class Connection:
    pass


print(collect_reports([Connection()]))
