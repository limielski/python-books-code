class Meter:
    def status(self):
        return "gotowy"


class TemperatureMeter(Meter):
    def bad_status(self):
        def render():
            return super().status()
        return render()

    def status(self):
        base_status = super().status

        def render():
            return f"Temperatura: {base_status()}"
        return render()


meter = TemperatureMeter()
try:
    meter.bad_status()
except RuntimeError as error:
    print(type(error).__name__)
print(meter.status())
