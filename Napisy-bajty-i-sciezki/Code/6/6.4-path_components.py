from pathlib import Path

path = Path("dane") / "proba.bin"
print(path.name)
print(path.stem)
print(path.suffix)
print(path.parent.name)
