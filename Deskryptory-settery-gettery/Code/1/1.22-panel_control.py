from functools import partial, partialmethod
import sys
import warnings


class Panel:
    def __init__(self, label, charge):
        if not self.valid_charge(charge):
            raise ValueError("niepoprawny stan początkowy")
        self.label = label
        self.charge = charge

    def recharge(self, units):
        if type(units) is not int or units < 0:
            raise ValueError("niepoprawny przyrost")
        self.charge += units
        return self.charge

    def report(self, level):
        return self.label, level

    @classmethod
    def from_text(cls, text):
        label, raw_charge = text.split(":", maxsplit=1)
        return cls(label, int(raw_charge))

    @staticmethod
    def valid_charge(value):
        return type(value) is int and value >= 0

    alarm = partialmethod(report, 2)
    explicit_report = staticmethod(partial(report, level=2))
    versioned_report = partial(report, level=2)


class RemotePanel(Panel):
    pass


def service(panel, operation, units):
    if operation == "odczyt":
        return panel.charge
    if operation == "doładuj":
        return panel.recharge(units)
    raise ValueError("nieznane polecenie serwisu")


def versioned_result(panel):
    if sys.version_info >= (3, 14):
        return panel.versioned_report()
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", category=FutureWarning)
        return panel.versioned_report(panel)


def main():
    first = Panel.from_text("A:40")
    second = RemotePanel.from_text("B:70")
    bound = first.recharge
    assert (bound.__self__, bound.__func__) == (first, Panel.recharge)
    after_service = service(first, "doładuj", 5)
    after_method = Panel.recharge(first, 5)
    other = service(second, "odczyt", 0)
    assert (after_service, after_method, other) == (45, 50, 70)
    assert type(second) is RemotePanel
    alarm = first.alarm()
    explicit = first.explicit_report(first)
    versioned = versioned_result(first)
    assert alarm == explicit == versioned
    print(first.charge, second.charge, alarm)


if __name__ == "__main__":
    main()
