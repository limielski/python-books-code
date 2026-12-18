import sys
from typing import TYPE_CHECKING, get_type_hints

if TYPE_CHECKING:
    from t7r03_service.model.stanowisko import Station

if sys.version_info >= (3, 14):
    from annotationlib import Format, get_annotations

    def describe(station: Station):
        return station.report()

    annotations = get_annotations(describe, format=Format.FORWARDREF)
    print("Brakujący typ:", type(annotations["station"]).__name__)
else:
    def describe(station: "Station"):
        return station.report()

print(
    "Moduł modelu załadowany:",
    "t7r03_service.model.stanowisko" in sys.modules,
)
try:
    get_type_hints(describe)
except NameError as error:
    print("Pełna ewaluacja:", type(error).__name__)
