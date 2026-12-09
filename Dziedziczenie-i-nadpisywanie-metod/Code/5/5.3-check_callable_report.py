class MissingReport:
    pass


class ReportAsData:
    report = None


class VirtualSensor:
    def report(self):
        return "V-01: 18.5 °C"


MISSING = object()


def require_report(device):
    report = getattr(device, "report", MISSING)
    if report is MISSING:
        raise AttributeError("Brak atrybutu report")
    if not callable(report):
        raise TypeError("Atrybut report nie jest wywoływalny")
    return report


for item in (MissingReport(), ReportAsData(), VirtualSensor()):
    try:
        report = require_report(item)
    except (AttributeError, TypeError) as error:
        print(type(error).__name__, str(error))
    else:
        print(report())
