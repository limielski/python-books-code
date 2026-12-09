import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory


def validate(document):
    if type(document) is not dict or set(document) != {"version", "count", "total"}:
        raise ValueError("Niepoprawne pola")
    if type(document["version"]) is not int or document["version"] != 1:
        raise ValueError("Nieobsługiwana wersja")
    for field in ("count", "total"):
        if type(document[field]) is not int or document[field] < 0:
            raise ValueError(f"Niepoprawna wartość: {field}")
    if document["count"] == 0 and document["total"] != 0:
        raise ValueError("Pusta seria musi mieć sumę zero")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Powtórzony klucz: {key}")
        result[key] = value
    return result


def apply(path, current, command, value=None, replace=os.replace):
    if command == "add":
        if type(value) is not int or value < 0:
            raise ValueError("Niepoprawny odczyt")
        count = current["count"] + 1
        total = current["total"] + value
        current.update(count=count, total=total)
        return current, None

    if value is not None:
        raise ValueError("Polecenie nie przyjmuje odczytu")

    if command == "load":
        try:
            candidate = json.loads(path.read_text(encoding="utf-8"),
                                   object_pairs_hook=unique_object)
            validate(candidate)
        except (OSError, ValueError) as error:
            return current, error
        return candidate, None

    if command == "save":
        validate(current)
        with TemporaryDirectory(dir=path.parent) as directory:
            candidate = Path(directory) / "kandydat.json"
            candidate.write_text(json.dumps(current), encoding="utf-8")
            replace(candidate, path)
        return current, None

    raise ValueError("Nieznane polecenie")


with TemporaryDirectory() as directory:
    path = Path(directory) / "odczyty.json"
    initial = {"version": 1, "count": 2, "total": 10}
    unchanged, problem = apply(path, initial, "load")
    print(unchanged is initial, type(problem).__name__, not path.exists())
    saved, problem = apply(path, initial, "save")
    print(saved is initial, problem is None)
    old = path.read_bytes()
    current, _ = apply(path, initial, "add", 3)
    print(current is initial, path.read_bytes() == old)

    def fail_before(candidate, target):
        raise OSError("Awaria przed zastąpieniem")

    def fail_after(candidate, target):
        os.replace(candidate, target)
        raise OSError("Awaria po zastąpieniu")

    for replace in (fail_before, fail_after):
        try:
            apply(path, current, "save", replace=replace)
        except OSError as error:
            print(str(error), path.read_bytes() == old, current["count"])

    loaded, problem = apply(path, current, "load")
    print(loaded == current, loaded is current, problem is None)

    path.write_text('{"version":2,"count":3,"total":13}', encoding="utf-8")
    rejected, problem = apply(path, current, "load")
    print(rejected is current, str(problem))
