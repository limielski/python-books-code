class NoReport:
    pass


class MisconfiguredMeter:
    def report(self):
        return f"Odczyt: {self.value}"


def read_report(device):
    try:
        report = device.report
    except AttributeError as original:
        raise TypeError("Dostawca nie udostępnia atrybutu report") from original

    return report()


for device in (NoReport(), MisconfiguredMeter()):
    try:
        print(read_report(device))
    except (TypeError, AttributeError) as error:
        print(type(error).__name__)
