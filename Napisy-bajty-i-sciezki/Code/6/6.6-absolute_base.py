from pathlib import Path

base = Path.cwd()
path = base / "dane" / "proba.bin"
print(path.is_absolute())
print(path)
