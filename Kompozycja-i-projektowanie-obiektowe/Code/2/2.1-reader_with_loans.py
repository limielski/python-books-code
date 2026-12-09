class Reader:
    def __init__(self, name):
        self.name = name
        self.loans = []

    def borrow(self, book_id):
        if book_id in self.loans:
            raise ValueError("already borrowed")
        if len(self.loans) >= 2:
            raise ValueError("limit reached")
        self.loans.append(book_id)

    def return_book(self, book_id):
        self.loans.remove(book_id)
