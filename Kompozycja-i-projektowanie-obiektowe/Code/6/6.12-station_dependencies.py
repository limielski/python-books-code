import builtins

from sample_storage import SampleStore

if hasattr(builtins, "sentinel"):
    MISSING = builtins.sentinel("MISSING")
else:
    MISSING = object()


class Station:
    def __init__(self, *, store, receiver=MISSING):
        if store is None:
            raise TypeError("Stanowisko wymaga magazynu")
        self.store = store
        self.receiver = [] if receiver is MISSING else receiver

    def register(self, sample):
        self.store.add(sample)
        if self.receiver is not None:
            self.receiver.append(sample.name)

    def report(self):
        return tuple(sample.name for sample in self.store.snapshot())


def build_station(*, store=None, make_store=SampleStore, receiver=MISSING):
    if store is None:
        store = make_store()
    return Station(store=store, receiver=receiver)
