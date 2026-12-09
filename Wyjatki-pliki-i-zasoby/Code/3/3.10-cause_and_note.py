from traceback import TracebackException


def read_value(records, key):
    value = records[key]
    try:
        return int(value)
    except (TypeError, ValueError) as error:
        raise ValueError(f"{key}: nie można odczytać wartości") from error


def inspect(records, key):
    try:
        return read_value(records, key)
    except ValueError as error:
        error.add_note("Etap: sprawdzanie odczytów magazynu")
        raise


records = {"A": "12", "B": None, "C": "x"}
diagnostics = []
for key in ("A", "B", "C", "D"):
    try:
        print(inspect(records, key))
    except ValueError as error:
        print(str(error), type(error.__cause__).__name__, error.__notes__)
        diagnostics.append(
            TracebackException.from_exception(error, capture_locals=False)
        )
    except KeyError as error:
        print(type(error).__name__, error.args[0])

for saved in diagnostics:
    report = "".join(saved.format())
    print(saved.exc_type_str, saved.__cause__.exc_type_str,
          all(note in report for note in saved.__notes__))
