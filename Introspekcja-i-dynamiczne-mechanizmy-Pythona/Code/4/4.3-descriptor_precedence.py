from inspect import getattr_static


class Label:
    def __get__(self, instance, owner):
        return "etykieta klasy"


class Panel:
    label = Label()

    @property
    def status(self):
        return "gotowy"


panel = Panel()
vars(panel).update(label="etykieta instancji", status="wpis techniczny")

assert panel.status == "gotowy"
assert getattr_static(panel, "status") is vars(Panel)["status"]
assert panel.label == "etykieta instancji"
assert getattr_static(panel, "label") == "etykieta instancji"
del panel.label
assert getattr_static(panel, "label") is vars(Panel)["label"]
assert panel.label == "etykieta klasy"

print("Właściwość ma priorytet. Etykieta odzyskana z klasy:", panel.label)
