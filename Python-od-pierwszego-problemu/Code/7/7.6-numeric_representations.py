from decimal import Decimal
from fractions import Fraction

print(0.1 + 0.2 == 0.3)
print(Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))
print(Decimal("0.1") == Decimal(0.1))

third = Fraction(1, 3)
print(third)
print(third + third + third == 1)
print(Decimal("1") / Decimal("3"))
