from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import subprocess
import sys


def main(source):
    source = Path(source).resolve()
    package = source / "t7r08_lab"
    with TemporaryDirectory() as tmp:
        archive = Path(tmp) / "lab.zip"
        with ZipFile(archive, "w") as z:
            for path in sorted(package.rglob("*")):
                if path.is_file() and "__pycache__" not in path.parts:
                    z.write(path, path.relative_to(source).as_posix())
        # Jednorazowe ustawienie ścieżki wyłącznie w próbie ZIP.
        code = """
import sys
from pathlib import Path
from importlib.resources import as_file
sys.path.insert(0, sys.argv[1])
from t7r08_lab import package_data
from t7r08_lab.path_consumer import read_for_legacy_tool
resource = package_data.calibration_resource()
print("Module file:", Path(package_data.__file__).is_file())
print("Resource:", package_data.load_data()["station"])
print("Bytes:", read_for_legacy_tool() == resource.read_bytes())
with as_file(resource) as path:
    print("Inside:", path.is_file())
print("After:", path.exists())
"""
        subprocess.run(
            [sys.executable, "-I", "-B", "-c", code, str(archive)],
            cwd=tmp, check=True, timeout=30,
        )


if __name__ == "__main__":
    main(sys.argv[1])
