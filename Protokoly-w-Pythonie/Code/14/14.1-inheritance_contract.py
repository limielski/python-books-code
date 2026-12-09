class SaveStorage:
    def save(self, state):
        raise NotImplementedError("Zaimplementuj save()")

    def load(self):
        raise NotImplementedError("Zaimplementuj load()")

class MemoryStorage(SaveStorage):
    def __init__(self):
        self._state = None

    def save(self, state):
        self._state = state

storage = MemoryStorage()
storage.save({"device": "Ada", "level": 3})
print("Obiekt utworzony poprawnie")
# print(storage.load())  # NotImplementedError
