from pathlib import Path
from tempfile import TemporaryDirectory

relative = Path("report.txt")
print("Relative:", not relative.is_absolute())
print("Based on cwd:", relative.absolute() == Path.cwd() / relative)

with TemporaryDirectory() as folder:
    root = Path(folder)
    first = root / "first"
    second = root / "second"
    first.mkdir()
    second.mkdir()
    print("Same name:", (first / relative).name == (second / relative).name)
    print("Same path:", first / relative == second / relative)
