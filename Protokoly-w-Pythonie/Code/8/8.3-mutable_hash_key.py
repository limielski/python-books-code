class MutableKey:
    def __init__(self, code):
        self.code = code

    def __eq__(self, other):
        if not isinstance(other, MutableKey):
            return NotImplemented
        return self.code == other.code

    def __hash__(self):
        return hash(self.code)

key = MutableKey("A")
store = {key: "skarb"}
key.code = "B"  # Naruszenie umowy klucza słownika
print(hash(key) == hash("B"))  # True
# Odtąd zachowanie wyszukiwania store[key] nie jest wiarygodne.
