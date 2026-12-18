from t7r04_lab import pomiar
from t7r04_lab.pomiar import *

print("Export:", adjust(40))
print("North in script:", "north" in globals())
print("North in package:", hasattr(pomiar, "north"))
from t7r04_lab.pomiar.north import _describe

print("Explicit:", _describe())
