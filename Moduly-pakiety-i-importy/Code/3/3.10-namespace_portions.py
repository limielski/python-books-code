from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here / "polnoc"), str(here / "poludnie")]
import t7r03_shared
from t7r03_shared import czujnik, zapas

print("Części:", [Path(path).parent.name for path in t7r03_shared.__path__])
print("Odczyty:", czujnik.Sensor().read(40), zapas.Sensor().read(50))
print("Ten sam moduł:", czujnik is zapas)
