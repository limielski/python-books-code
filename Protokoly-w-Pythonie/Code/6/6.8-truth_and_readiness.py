class SampleBuffer:
    def __init__(self, samples, *, calibrated):
        self._samples = tuple(samples)
        self.calibrated = calibrated

    def __len__(self):
        return len(self._samples)

    def ready(self):
        return self.calibrated and bool(self)


def describe(buffer):
    if buffer is None:
        return "brak źródła"
    return "gotowy" if buffer.ready() else "oczekuje"


for samples in [[], [0]]:
    for calibrated in [False, True]:
        buffer = SampleBuffer(samples, calibrated=calibrated)
        assert bool(buffer) == bool(samples)
        assert buffer.ready() == (bool(samples) and calibrated)
        print(len(buffer), calibrated, describe(buffer))
assert describe(None) == "brak źródła"
