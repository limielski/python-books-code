from pathlib import Path
import t7r02_probe


cached = t7r02_probe.__spec__.cached
print("Specyfikacja wskazuje pyc:", Path(cached).suffix == ".pyc")
print("Starszy atrybut ustawiony:", "__cached__" in vars(t7r02_probe))
