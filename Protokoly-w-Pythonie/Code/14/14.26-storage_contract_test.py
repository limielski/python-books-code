from abc import ABC, abstractmethod
import json
from pathlib import Path
from tempfile import TemporaryDirectory


class Storage(ABC):
    @abstractmethod
    def save(self, value: str) -> None: ...

    @abstractmethod
    def load(self) -> str: ...


class MemoryStorage(Storage):
    def __init__(self):
        self._data = {}

    def save(self, value):
        self._data["report"] = value

    def load(self):
        return self._data["report"]


class JsonStorage(Storage):
    def __init__(self, path):
        self._path = path

    def save(self, value):
        self._path.write_text(json.dumps(value), encoding="utf-8")

    def load(self):
        try:
            text = self._path.read_text(encoding="utf-8")
        except FileNotFoundError as error:
            raise KeyError("report") from error
        value = json.loads(text)
        if not isinstance(value, str):
            raise ValueError("Raport w JSON powinien być napisem")
        return value


def check_storage(storage):
    """Wywołuj na świeżym, pustym magazynie."""
    try:
        storage.load()
    except KeyError:
        pass
    else:
        raise AssertionError("Odczyt pustego magazynu powinien zgłosić błąd")
    for value in ("kalibracja zakończona", ""):
        storage.save(value)
        restored = storage.load()
        if restored != value:
            raise AssertionError("Odczyt nie odtworzył raportu")


with TemporaryDirectory() as directory:
    path = Path(directory) / "report.json"
    for storage in (MemoryStorage(), JsonStorage(path)):
        check_storage(storage)
        print(type(storage).__name__, "spełnia test umowy")
