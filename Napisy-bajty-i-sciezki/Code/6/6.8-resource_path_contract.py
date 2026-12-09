from pathlib import Path

def resource_path(base: Path) -> Path:
    if not base.is_absolute():
        raise ValueError("baza musi być bezwzględna")
    return base / "dane" / "proba.bin"
