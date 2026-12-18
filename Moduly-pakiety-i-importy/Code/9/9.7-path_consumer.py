from importlib.resources import as_file
from pathlib import Path

from .package_data import calibration_resource


def legacy_read(path):
    if not isinstance(path, Path):
        raise TypeError("Expected a Path")
    return path.read_bytes()


def read_for_legacy_tool():
    resource = calibration_resource()
    with as_file(resource) as path:
        return legacy_read(path)
