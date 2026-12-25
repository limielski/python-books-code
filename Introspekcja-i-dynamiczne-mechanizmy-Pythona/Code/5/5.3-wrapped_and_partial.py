from functools import partial, wraps
from inspect import Signature, signature, unwrap


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 5.3")


def describe(code, *, unit="V"):
    return f"{code} {unit}"


@wraps(describe)
def traced(*args, **kwargs):
    return describe(*args, **kwargs)


class Formatter:
    def __call__(self, value, *, width=2):
        return str(value).rjust(width)


def advertised(*args):
    return args


check(unwrap(traced) is describe)
check(signature(traced) == signature(describe))
check(tuple(signature(traced, follow_wrapped=False).parameters) == ("args", "kwargs"))
check(tuple(signature(partial(describe, "A")).parameters) == ("unit",))
check(tuple(signature(Formatter()).parameters) == ("value", "width"))
advertised.__signature__ = Signature()
check(not signature(advertised).parameters)
check(advertised(1, 2) == (1, 2))
for label, action in (
    ("z dekoratorem", traced),
    ("z ustalonym kodem", partial(describe, "A")),
    ("instancja", Formatter()),
):
    print(label, signature(action))
