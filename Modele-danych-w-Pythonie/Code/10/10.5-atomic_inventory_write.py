import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory


def write_inventory(target, document, *, before_commit=lambda: None):
    with TemporaryDirectory(dir=target.parent) as pending:
        temporary = Path(pending) / "inventory.json"
        with temporary.open("x", encoding="utf-8") as stream:
            stream.write(document)
            stream.flush()
            os.fsync(stream.fileno())
        before_commit()
        os.replace(temporary, target)


def interrupt():
    raise RuntimeError("Przerwano przed podmianą")


with TemporaryDirectory() as directory:
    target = Path(directory) / "inventory.json"
    first = json.dumps({"schema": 1, "lab": "Łódź", "parts": []})
    next_document = json.dumps({"schema": 1, "lab": "Łódź", "parts": [
        {"code": "A", "count": 2},
    ]})
    write_inventory(target, first)
    original = target.read_bytes()
    try:
        write_inventory(target, next_document, before_commit=interrupt)
    except RuntimeError as error:
        if target.read_bytes() != original:
            raise AssertionError("Przerwanie naruszyło poprzedni plik")
        if list(target.parent.iterdir()) != [target]:
            raise AssertionError("Pozostały pliki robocze")
        print(error)
    else:
        raise AssertionError("Oczekiwano przerwania zapisu")
    write_inventory(target, next_document)
    if target.read_text(encoding="utf-8") != next_document:
        raise AssertionError("Zapisana treść różni się od oczekiwanej")
    print("Pełna zawartość zatwierdzona")
