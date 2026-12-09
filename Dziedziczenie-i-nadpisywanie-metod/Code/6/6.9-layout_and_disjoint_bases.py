import typing


try:
    class Incompatible(list, dict):
        pass
except TypeError as error:
    print("Układ instancji:", type(error).__name__)

if hasattr(typing, "disjoint_base"):
    @typing.disjoint_base
    class Reading:
        pass

    @typing.disjoint_base
    class Calibration:
        pass

    class Combined(Reading, Calibration):
        pass

    print("Dekorator dostępny:", True)
    print("Klasa utworzona przez interpreter:", Combined.__name__)
else:
    print("Dekorator dostępny:", False)
