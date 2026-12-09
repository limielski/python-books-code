from pathlib import Path

def resource_paths(base: Path):
    if not base.is_absolute():
        raise ValueError("baza musi być bezwzględna")
    directory = base / "dane"
    return directory / "odczyty.txt", directory / "proba.bin"
