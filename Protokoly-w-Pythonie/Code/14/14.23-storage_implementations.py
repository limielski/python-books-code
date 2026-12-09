from abc import ABC, abstractmethod
from pathlib import Path
from tempfile import TemporaryDirectory
import json

class Storage(ABC):
    @abstractmethod
    def save(self, state: dict) -> None:
        pass

    @abstractmethod
    def load(self) -> dict:
        pass

    def roundtrip(self, state: dict) -> bool:
        self.save(state)
        return self.load() == state

class MemoryStorage(Storage):
    def __init__(self):
        self._data = {}

    def save(self, state: dict) -> None:
        self._data = state.copy()

    def load(self) -> dict:
        return self._data.copy()

class JsonStorage(Storage):
    def __init__(self, path: Path):
        self.path = path

    def save(self, state: dict) -> None:
        text = json.dumps(state, ensure_ascii=False)
        self.path.write_text(text, encoding="utf-8")

    def load(self) -> dict:
        text = self.path.read_text(encoding="utf-8")
        return json.loads(text)

def check_storage(storage: Storage) -> None:
    state = {"device": "Ada", "level": 5}
    print(type(storage).__name__, storage.roundtrip(state))

check_storage(MemoryStorage())
with TemporaryDirectory() as directory:
    path = Path(directory) / "save.json"
    check_storage(JsonStorage(path))
# MemoryStorage True
# JsonStorage True
