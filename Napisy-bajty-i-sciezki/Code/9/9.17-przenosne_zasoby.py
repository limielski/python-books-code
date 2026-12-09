from pathlib import Path, PurePosixPath, PureWindowsPath


def compare_path(text: str) -> tuple[PurePosixPath, PureWindowsPath]:
    return PurePosixPath(text), PureWindowsPath(text)


def read_resources(base: Path) -> tuple[str, bytes]:
    if not base.is_absolute():
        raise ValueError("katalog bazowy musi być bezwzględny")
    data = base / "dane"
    log = (data / "odczyty.txt").read_text(encoding="utf-8")
    sample = (data / "proba.bin").read_bytes()
    return log, sample
