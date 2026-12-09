from pathlib import Path

print("Katalog roboczy:", Path.cwd())
relative = Path("dane") / "proba.bin"
print("Względna:", relative)
print("Bezwzględna?", relative.is_absolute())
