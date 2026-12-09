from dataclasses import dataclass

@dataclass(frozen=True)
class Stock:
    amount: int
    def __post_init__(self):
        if type(self.amount) is not int:
            raise TypeError("amount")
        if self.amount < 0:
            raise ValueError("negative amount")

print(Stock(2))
try:
    Stock(-1)
except ValueError:
    print("rejected")
