class ComposedReader:
    def __init__(self, name):
        self.name = name
        self._loans = Loans()

    def borrow(self, book_id):
        if self._loans.contains(book_id):
            raise ValueError("already borrowed")
        if self._loans.count() >= 2:
            raise ValueError("limit reached")
        self._loans.add(book_id)

    def return_book(self, book_id):
        self._loans.remove(book_id)

    def borrowed(self):
        return self._loans.items()
