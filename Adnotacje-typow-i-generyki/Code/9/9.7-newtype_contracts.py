from typing import NewType

OrderId = NewType("OrderId", int)
PageCount = NewType("PageCount", int)

def report_order(order: OrderId, pages: PageCount) -> str:
    return f"{order}: {pages} stron"

order = OrderId(12)
pages = PageCount(40)
print(report_order(order, pages))
