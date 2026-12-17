from datetime import UTC, datetime


class Meter:
    def __init__(self, label, *, registered_at=None):
        self.label = label
        if registered_at is None:
            registered_at = datetime.now(UTC)
        self.registered_at = registered_at


class TemperatureMeter(Meter):
    def __init__(self, label, *, sensor, registered_at=None):
        super().__init__(label, registered_at=registered_at)
        self.sensor = sensor


new_meter = TemperatureMeter("T-01", sensor="PT100")
saved_time = datetime(2025, 1, 15, 8, 30, tzinfo=UTC)
restored_meter = TemperatureMeter(
    "T-02", sensor="PT100", registered_at=saved_time
)

print("Nowy czas ma strefę UTC:", new_meter.registered_at.tzinfo is UTC)
print("Odtworzony czas:", restored_meter.registered_at.isoformat())
