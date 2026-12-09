import sys
from typing import get_type_hints


if sys.version_info >= (3, 14):
    from annotationlib import Format, get_annotations
else:
    from inspect import get_annotations


class Job:
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if sys.version_info >= (3, 14):
            own = get_annotations(cls, format=Format.STRING)
        else:
            own = get_annotations(cls, eval_str=False)
        assert own == {"target": "Target"}
        print("Pola deklaracji:", tuple(own))


if sys.version_info >= (3, 14):
    class Export(Job):
        target: Target

    from annotationlib import ForwardRef

    assert isinstance(get_annotations(Export, format=Format.FORWARDREF)["target"], ForwardRef)
    try:
        get_annotations(Export, format=Format.VALUE)
    except NameError:
        print("VALUE będzie dostępne po definicji Target")
    else:
        raise AssertionError("Brakująca nazwa powinna zgłosić błąd")
else:
    try:
        class Eager(Job):
            target: Target
    except NameError:
        assert "Eager" not in globals()
    else:
        raise AssertionError("Nazwa powinna być rozwiązana w ciele")

    class Export(Job):
        target: "Target"


class Target:
    pass


assert get_type_hints(Export)["target"] is Target
print("Wartość adnotacji rozpoznana po definicji Target")
