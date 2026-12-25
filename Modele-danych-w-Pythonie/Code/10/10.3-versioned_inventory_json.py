import json
from dataclasses import dataclass


@dataclass(frozen=True)
class Part:
    code: str
    count: int

    def __post_init__(self):
        if type(self.code) is not str or not self.code.strip():
            raise ValueError("Niepoprawny kod części")
        if type(self.count) is not int or self.count < 0:
            raise ValueError("Niepoprawna liczba sztuk")


@dataclass(frozen=True)
class Snapshot:
    lab: str
    parts: tuple[Part, ...]

    def __post_init__(self):
        if type(self.lab) is not str or not self.lab.strip():
            raise ValueError("Niepoprawna nazwa laboratorium")
        if type(self.parts) is not tuple or any(type(p) is not Part for p in self.parts):
            raise ValueError("Oczekiwano krotki części")
        if len({p.code for p in self.parts}) != len(self.parts):
            raise ValueError("Powtórzony kod części")


def encode(snapshot):
    payload = {
        "schema": 1,
        "lab": snapshot.lab,
        "parts": [{"code": p.code, "count": p.count} for p in snapshot.parts],
    }
    return json.dumps(payload, ensure_ascii=False, allow_nan=False, sort_keys=True)


def unique_fields(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError(f"Powtórzone pole JSON: {key}")
        data[key] = value
    return data


def reject_constant(value):
    raise ValueError(f"Niedozwolony literał liczbowy: {value}")


def decode(text):
    data = json.loads(text, object_pairs_hook=unique_fields, parse_constant=reject_constant)
    if type(data) is not dict or set(data) != {"schema", "lab", "parts"}:
        raise ValueError("Nieoczekiwane pola dokumentu")
    if type(data["schema"]) is not int or data["schema"] != 1:
        raise ValueError("Nieobsługiwana wersja schematu")
    if type(data["parts"]) is not list:
        raise ValueError("Lista części wymaga tablicy JSON")
    parts = []
    for item in data["parts"]:
        if type(item) is not dict or set(item) != {"code", "count"}:
            raise ValueError("Nieoczekiwane pola części")
        parts.append(Part(item["code"], item["count"]))
    return Snapshot(data["lab"], tuple(parts))


empty = Snapshot("Łódź", ())
filled = Snapshot("Łódź", (Part("Ł-01", 2), Part("B", 0)))
for before in (empty, filled):
    document = encode(before)
    after = decode(document)
    if after != before or after is before or encode(after) != document:
        raise AssertionError("Odtworzenie zmieniło treść lub nie utworzyło migawki")
    print(document)
for malformed in (
    '{', '{"schema": true, "lab": "A", "parts": []}',
    '{"schema": 1, "lab": "A", "parts": [], "other": 0}',
    '{"schema": 1, "lab": "A"}',
    '{"schema": 1, "lab": "A", "parts": [{"code": "A", "count": NaN}]}',
    '{"schema": 1, "lab": "A", "parts": [{"code": "A", "count": true}]}',
    '{"schema": 1, "lab": "A", "parts": [{"code": "A", "code": "B", "count": 0}]}',
    '{"schema": 1, "lab": "A", "parts": [{"code": "A", "count": 1}, {"code": "A", "count": 2}]}',
):
    try:
        decode(malformed)
    except ValueError:
        pass
    else:
        raise AssertionError(f"Przyjęto wadliwy dokument: {malformed!r}")
