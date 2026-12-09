class Loans:
    def __init__(self):
        self._ids = []

    def contains(self, book_id):
        return book_id in self._ids

    def add(self, book_id):
        if self.contains(book_id):
            raise ValueError("already borrowed")
        self._ids.append(book_id)

    def remove(self, book_id):
        self._ids.remove(book_id)

    def count(self):
        return len(self._ids)

    def items(self):
        return tuple(self._ids)
