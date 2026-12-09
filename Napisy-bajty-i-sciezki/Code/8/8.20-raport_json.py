from dataclasses import dataclass
import json
from pathlib import Path


FIELDS = {"version", "device", "count", "warnings"}


@dataclass(frozen=True)
class Report:
    device: str
    warnings: tuple[str, ...]


def validate(document: object) -> Report:
    if type(document) is not dict or set(document) != FIELDS:
        raise ValueError("niezgodny zestaw pól raportu")
    version, device = document["version"], document["device"]
    count, warnings = document["count"], document["warnings"]
    if type(version) is not int or version != 1:
        raise ValueError("nieobsługiwana wersja")
    if type(device) is not str or not device.strip():
        raise ValueError("brak identyfikatora urządzenia")
    if type(warnings) is not list or any(type(item) is not str for item in warnings):
        raise ValueError("ostrzeżenia muszą być tablicą napisów")
    if type(count) is not int or count != len(warnings):
        raise ValueError("niezgodna liczba ostrzeżeń")
    return Report(device, tuple(warnings))


def unique_fields(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"powtórzone pole {key!r}")
        result[key] = value
    return result


def reject_constant(token: str) -> None:
    raise ValueError(f"wartość spoza JSON: {token}")


def parse_document(text: str) -> object:
    return json.loads(text, object_pairs_hook=unique_fields, parse_constant=reject_constant)


def load_report(path: Path) -> Report:
    return validate(parse_document(path.read_text(encoding="utf-8")))


def write_report(path: Path, report: Report) -> None:
    if type(report.warnings) is not tuple:
        raise ValueError("raport powinien zawierać krotkę ostrzeżeń")
    warnings = list(report.warnings)
    document = {"version": 1, "device": report.device, "count": len(warnings), "warnings": warnings}
    validate(document)
    payload = (json.dumps(document, ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")
    with path.open("xb") as stream:
        stream.write(payload)
