class Source:
    tag = "baza"

    def path(self):
        return ("Source",)


class Left(Source):
    def path(self):
        return ("Left", *super().path())


class Right(Source):
    tag = "prawa gałąź"

    def path(self):
        return ("Right", *super().path())


class End(Left, Right):
    pass


class ReversedEnd(Right, Left):
    pass


assert End.__mro__ == (End, Left, Right, Source, object)
assert End.tag == "prawa gałąź"
assert End().path() == ("Left", "Right", "Source")
assert ReversedEnd().path() == ("Right", "Left", "Source")
print("Źródło tag:", End.tag, "kolejność wykonania:", End().path())
try:
    class Inconsistent(End, ReversedEnd):
        pass
except TypeError:
    print("Sprzecznego porządku baz nie da się scalić")
else:
    raise AssertionError("Oczekiwano konfliktu MRO")
