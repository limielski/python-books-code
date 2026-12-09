from inspect import get_annotations


def expected_unit_type():
    print("Obliczenie adnotacji")
    return str


class MeasurementStation:
    unit: expected_unit_type()


print("Definicja klasy wykonana")
first = MeasurementStation()
print("Czy stanowisko ma jednostkę?", hasattr(first, "unit"))
print("Odczyt metadanych")
annotations = get_annotations(MeasurementStation)
print("Odczytano opis typu str:", annotations["unit"] is str)
