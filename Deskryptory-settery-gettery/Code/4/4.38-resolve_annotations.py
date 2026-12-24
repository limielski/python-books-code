import sys
from typing import get_type_hints


class Record:
    parent: "Record"


if get_type_hints(Record)["parent"] is not Record:
    raise RuntimeError("Nie udało się rozwiązać typu Record")

if sys.version_info >= (3, 14):
    from annotationlib import Format, ForwardRef, get_annotations

    class Base:
        def __init_subclass__(cls):
            super().__init_subclass__()
            pending = get_annotations(cls, format=Format.FORWARDREF)
            if not isinstance(pending["parent"], ForwardRef):
                raise RuntimeError("Oczekiwano odwołania do przyszłego typu")

    class FutureRecord(Base):
        parent: FutureRecord

    if get_type_hints(FutureRecord)["parent"] is not FutureRecord:
        raise RuntimeError("Nie udało się rozwiązać typu FutureRecord")

print("OK")
