import json
from pathlib import Path
from tempfile import TemporaryDirectory


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Powtórzony klucz: {key}")
        result[key] = value
    return result


def reject_constant(token):
    raise ValueError(f"Niedozwolony token: {token}")


def validate(data):
    if type(data) is not dict or set(data) != {"count"}:
        raise ValueError("Oczekiwano obiektu z polem count")
    if type(data["count"]) is not int or data["count"] < 0:
        raise ValueError("Licznik musi być nieujemną liczbą całkowitą")


def inspect(path, current):
    try:
        stream = path.open(encoding="utf-8")
    except FileNotFoundError as error:
        return "brak", current, error
    except OSError as error:
        return "odczyt", current, error

    try:
        with stream:
            text = stream.read()
    except UnicodeDecodeError as error:
        return "kodowanie", current, error
    except OSError as error:
        return "odczyt", current, error

    try:
        data = json.loads(text, object_pairs_hook=unique_object,
                          parse_constant=reject_constant)
    except json.JSONDecodeError as error:
        return "składnia", current, error
    except ValueError as error:
        return "dokument", current, error

    try:
        validate(data)
    except ValueError as error:
        return "schemat", current, error
    return "poprawny", data, None


current = {"count": 7}
with TemporaryDirectory() as directory:
    root = Path(directory)
    path = root / "odczyty.json"
    for candidate in (path, root):
        status, retained, error = inspect(candidate, current)
        print(status, retained is current, type(error).__name__)
    for raw in (bytes([255]), b"{", b'{"count":NaN}',
                b'{"count":1,"count":2}', b"{}", b'{"count":0}'):
        path.write_bytes(raw)
        status, retained, error = inspect(path, current)
        print(status, retained, retained is current,
              type(error).__name__, path.read_bytes() == raw)
