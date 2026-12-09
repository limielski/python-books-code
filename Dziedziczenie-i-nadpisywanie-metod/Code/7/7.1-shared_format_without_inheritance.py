def format_status(label, state):
    return f"{label}: {state}"


class Meter:
    def __init__(self, label):
        self.label = label

    def report(self):
        return format_status(self.label, "gotowy")


class DiagnosticPanel:
    def __init__(self, label):
        self.label = label

    def report(self):
        return format_status(self.label, "widoczny")


print(Meter("T-01").report())
print(DiagnosticPanel("P-01").report())
