import json
import math
from decimal import Decimal


def reject_constant(token):
    raise ValueError(f"Niedozwolony token: {token}")


print(json.loads("0.1", parse_float=Decimal) + Decimal("0.2"))
print(json.loads("12", parse_int=Decimal).__class__.__name__)
try:
    json.loads("NaN", parse_constant=reject_constant)
except ValueError as error:
    print(error)
result = json.loads("1e999", parse_constant=reject_constant)
print("Skończony float:", math.isfinite(result))
