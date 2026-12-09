from enum import Enum


class StockStatus(Enum):
    EMPTY = "empty"
    AVAILABLE = "available"


def describe_stock(stock):
    return StockStatus.AVAILABLE if stock > 0 else StockStatus.EMPTY


for stock in (0, 1):
    status = describe_stock(stock)
    print(status.name, status.value, status is StockStatus.EMPTY)

StockStatus.EMPTY._add_value_alias_("pusty")
old_status = StockStatus("pusty")
print(old_status is StockStatus.EMPTY, old_status.value)
try:
    StockStatus("pustyy")
except ValueError as error:
    print(type(error).__name__)
