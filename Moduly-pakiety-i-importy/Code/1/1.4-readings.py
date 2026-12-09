import kalibracja
from kalibracja import adjust

print("North:", kalibracja.adjust(10))
print("South:", adjust(20))
print("Same function:", kalibracja.adjust is adjust)
