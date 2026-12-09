from pathlib import Path

base = Path.cwd()
path = base / "dane" / "odczyty.txt"
print(path.parts[-2:])
print(path.is_absolute())
