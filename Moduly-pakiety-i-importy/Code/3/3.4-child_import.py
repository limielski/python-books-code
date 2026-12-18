import sys
import t7r03_lab.pomiar.czujnik
from t7r03_lab.pomiar import czujnik

print("Same:", t7r03_lab.pomiar.czujnik is czujnik)
print("Cache:", sys.modules["t7r03_lab.pomiar.czujnik"] is czujnik)
print("Reading:", czujnik.Sensor().read(40))
print("Inherited label:", hasattr(t7r03_lab.pomiar, "label"))
