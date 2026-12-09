class Meter:
    def __init__(self):
        self.reads = 0

    @property
    def reading(self):
        self.reads += 1
        return 12


def read_after_check(meter, name):
    if hasattr(meter, name):
        return getattr(meter, name)
    raise ValueError(f"Brak odczytu {name}")


two_reads = Meter()
one_read = Meter()
after_check = read_after_check(two_reads, "reading")
direct = getattr(one_read, "reading")
assert after_check == direct == 12
assert (two_reads.reads, one_read.reads) == (2, 1)
print("Sprawdzenie i odczyt:", two_reads.reads)
print("Pojedynczy odczyt:", one_read.reads)
