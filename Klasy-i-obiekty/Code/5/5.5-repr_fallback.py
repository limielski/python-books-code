class OdczytDiagnostyczny:
    def __repr__(self):
        return "<Odczyt: oczekiwanie na dane>"


class OdczytPanelowy:
    def __str__(self):
        return "Oczekiwanie na dane"


diagnoza = OdczytDiagnostyczny()
panel = OdczytPanelowy()
print(str(diagnoza))
print(repr(diagnoza))
print(str(panel))
print(repr(panel) == str(panel))
