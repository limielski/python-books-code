from collections import namedtuple
from copy import replace


StockRecord = namedtuple("StockRecord", "label stock history")
original = StockRecord("A1", 100, [100])
updated = replace(original, stock=70)

print(original.stock, updated.stock, type(original) is type(updated))
print("Równe wyniki:", updated == original._replace(stock=70))
print("Ta sama historia:", original.history is updated.history)
