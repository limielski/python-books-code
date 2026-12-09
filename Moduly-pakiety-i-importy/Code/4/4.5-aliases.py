import t7r04_lab.pomiar.north as north
import t7r04_lab.pomiar.south as south
from t7r04_lab.pomiar.north import adjust as north_adjust
from t7r04_lab.pomiar.south import adjust as south_adjust

print("North:", north.adjust(40), north_adjust(40))
print("South:", south.adjust(40), south_adjust(40))
print("Same:", north.adjust is north_adjust)
print("Different:", north_adjust is not south_adjust)
