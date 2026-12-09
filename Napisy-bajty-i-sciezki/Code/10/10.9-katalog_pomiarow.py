from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path


RESOURCES = {
    "dane/odczyty.txt": "utf-8",
    "dane/proba.bin": "binary",
    "dane/raport.json": "json/utf-8",
}
SAMPLE = b"\x00\xff\x80\x2a"


@dataclass(frozen=True)
class Preview:
    lines: tuple[str, ...]
    sample: bytes
    warning_count: int


def json_bytes(document: object) -> bytes:
    text = json.dumps(document, ensure_ascii=False, allow_nan=False)
    return (text + "\n").encode("utf-8")


def write_new(path: Path, data: bytes) -> None:
    with path.open("xb") as stream:
        stream.write(data)


def warning_count(log: str) -> int:
    return sum(line.startswith("WARN:") for line in log.splitlines())


def build_catalog(base: Path, log: str) -> None:
    if not base.is_absolute():
        raise ValueError("katalog bazowy musi być bezwzględny")
    resources = {
        "dane/odczyty.txt": log.encode("utf-8"),
        "dane/proba.bin": SAMPLE,
        "dane/raport.json": json_bytes({"version": 1, "warning_count": warning_count(log)}),
    }
    manifest = {
        "version": 1,
        "files": {
            name: {"kind": RESOURCES[name], "size": len(data), "sha256": sha256(data).hexdigest()}
            for name, data in resources.items()
        },
    }
    base.mkdir()
    (base / "dane").mkdir()
    for name, data in resources.items():
        write_new(base / name, data)
    write_new(base / "manifest.json", json_bytes(manifest))


def distinct_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("powtórzona nazwa w dokumencie JSON")
    return result


def metadata(base: Path) -> dict[str, object]:
    manifest = json.loads(
        (base / "manifest.json").read_text(encoding="utf-8"), object_pairs_hook=distinct_object
    )
    if (
        type(manifest) is not dict or set(manifest) != {"version", "files"}
        or type(manifest["version"]) is not int or manifest["version"] != 1
        or type(manifest["files"]) is not dict or set(manifest["files"]) != set(RESOURCES)
    ):
        raise ValueError("niepoprawny manifest")
    return manifest["files"]


def verify_resource(base: Path, name: str, declared: object) -> bytes:
    if (
        type(declared) is not dict or set(declared) != {"kind", "size", "sha256"}
        or declared["kind"] != RESOURCES[name]
        or type(declared["size"]) is not int or declared["size"] < 0
        or type(declared["sha256"]) is not str
    ):
        raise ValueError(f"niepoprawne metadane zasobu {name}")
    data = (base / name).read_bytes()
    if len(data) != declared["size"]:
        raise ValueError(f"niezgodny rozmiar zasobu {name}")
    if sha256(data).hexdigest() != declared["sha256"]:
        raise ValueError(f"niezgodna suma kontrolna zasobu {name}")
    return data


def verify_and_preview(base: Path, limit: int) -> Preview:
    if not base.is_absolute():
        raise ValueError("katalog bazowy musi być bezwzględny")
    if type(limit) is not int:
        raise TypeError("limit musi być liczbą całkowitą")
    if limit < 0:
        raise ValueError("limit musi być nieujemny")

    declared = metadata(base)
    resources = {name: verify_resource(base, name, declared[name]) for name in RESOURCES}
    log = resources["dane/odczyty.txt"].decode("utf-8")
    sample = resources["dane/proba.bin"]
    report = json.loads(resources["dane/raport.json"].decode("utf-8"), object_pairs_hook=distinct_object)
    if sample != SAMPLE:
        raise ValueError("niepoprawny rekord próbny")
    count = warning_count(log)
    if (
        type(report) is not dict or set(report) != {"version", "warning_count"}
        or type(report["version"]) is not int or report["version"] != 1
        or type(report["warning_count"]) is not int or report["warning_count"] != count
    ):
        raise ValueError("raport jest niespójny z rejestrem")

    return Preview(tuple(log.splitlines()[:limit]), sample, count)
