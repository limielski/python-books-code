from pathlib import Path

base = Path("projekt")
path = base / "dane" / "proba.bin"
print(path)
print(path == Path("projekt", "dane", "proba.bin"))
