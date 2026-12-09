class BufferTransaction:
    def __init__(self, device):
        self.device = device

    def __enter__(self):
        # Zapisujemy migawkę stanu przed zmianami
        self._saved_budget = self.device.budget
        self._saved_items = list(self.device.items)
        return self.device

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            # Wystąpił błąd -> wycofujemy wszystkie zmiany!
            print(f"[Rollback] Anulowano transakcję z powodu: {exc_val}")
            self.device.budget = self._saved_budget
            self.device.items = self._saved_items
        # Zwracamy False, aby program wiedział, że transakcja się nie udała
        return False


class Device:
    def __init__(self, budget, capacity):
        self.budget = budget
        self.capacity = capacity
        self.items = []

    def add_item(self, item):
        if len(self.items) >= self.capacity:
            raise OverflowError("Bufor jest pełny")
        self.items.append(item)


device = Device(budget=200, capacity=1)

try:
    with BufferTransaction(device) as p:
        p.budget -= 50
        p.add_item("Próbka A")
        p.budget -= 100
        p.add_item("Próbka B")  # To wywoła OverflowError!
except OverflowError as err:
    print("Komunikat dla operatora:", err)

print("Budżet próbkowania po wycofaniu:", device.budget)   # 200 (przywrócono budżet)
print("Bufor:", device.items)                     # [] (przywrócono poprzednią zawartość)
