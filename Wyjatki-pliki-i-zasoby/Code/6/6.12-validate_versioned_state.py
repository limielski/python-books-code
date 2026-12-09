import json
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory


def validate(document):
    if type(document) is not dict or set(document) != {"version", "warehouses"}:
        raise ValueError("Niepoprawne pola dokumentu")
    if type(document["version"]) is not int or document["version"] != 1:
        raise ValueError("Nieobsługiwana wersja")
    if type(document["warehouses"]) is not dict:
        raise ValueError("Magazyny muszą być słownikiem")

    seen = set()
    for record in document["warehouses"].values():
        if type(record) is not dict or set(record) != {"stock", "devices"}:
            raise ValueError("Niepoprawny opis magazynu")
        if type(record["stock"]) is not int or record["stock"] < 0:
            raise ValueError("Niepoprawny zapas")
        if type(record["devices"]) is not list:
            raise ValueError("Urządzenia muszą być listą")
        for identifier in record["devices"]:
            if type(identifier) is not str or not identifier or identifier in seen:
                raise ValueError("Niepoprawny lub powtórzony identyfikator")
            seen.add(identifier)


valid = {"version": 1, "warehouses": {
    "A": {"stock": 0, "devices": ["T1"]},
    "B": {"stock": 6, "devices": ["T2"]},
}}
with TemporaryDirectory() as directory:
    path = Path(directory) / "magazyny.json"
    original = json.dumps(valid).encode("utf-8")
    path.write_bytes(original)
    validate(json.loads(path.read_text(encoding="utf-8")))
    duplicate = deepcopy(valid)
    duplicate["warehouses"]["B"]["devices"] = ["T1"]
    for candidate in (duplicate, {**valid, "version": 2}):
        try:
            validate(candidate)
        except ValueError as error:
            print(str(error), path.read_bytes() == original)
