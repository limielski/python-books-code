from functools import partial, wraps
from inspect import Signature, signature, unwrap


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


assert unwrap(traced) is describe
assert signature(traced) == signature(describe)
assert tuple(signature(traced, follow_wrapped=False).parameters) == ("args", "kwargs")
assert tuple(signature(partial(describe, "A")).parameters) == ("unit",)
assert tuple(signature(Formatter()).parameters) == ("value", "width")
advertised.__signature__ = Signature()
assert not signature(advertised).parameters
assert advertised(1, 2) == (1, 2)
for label, action in (
    ("z dekoratorem", traced),
    ("z ustalonym kodem", partial(describe, "A")),
    ("instancja", Formatter()),
):
    print(label, signature(action))
