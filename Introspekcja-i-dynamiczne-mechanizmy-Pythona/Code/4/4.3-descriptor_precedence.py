from inspect import getattr_static


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 4.3")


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

check(panel.status == "gotowy")
check(getattr_static(panel, "status") is vars(Panel)["status"])
check(panel.label == "etykieta instancji")
check(getattr_static(panel, "label") == "etykieta instancji")
del panel.label
check(getattr_static(panel, "label") is vars(Panel)["label"])
check(panel.label == "etykieta klasy")

print("Właściwość ma priorytet. Etykieta odzyskana z klasy:", panel.label)
