from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
import os
import venv


def run(python, code):
    return check_output(
        [str(python), "-I", "-B", "-c", code],
        text=True,
    ).strip()


def prepare(folder, offset):
    venv.create(folder, with_pip=False)
    if os.name == "nt":
        python = folder / "Scripts" / "python.exe"
    else:
        python = folder / "bin" / "python"

    query = "import sysconfig; print(sysconfig.get_path('purelib'))"
    packages = Path(run(python, query)).resolve()
    if not packages.is_relative_to(folder.resolve()):
        raise RuntimeError("Unexpected package directory")

    module = packages / "probe_calibration.py"
    module.write_text(
        f"def adjust(raw):\n    return raw + {offset}\n",
        encoding="utf-8",
    )
    return python


with TemporaryDirectory() as name:
    root = Path(name)
    first = prepare(root / "a", 2)
    second = prepare(root / "b", 3)
    program = "from probe_calibration import adjust; print(adjust(40))"

    print("A", run(first, program))
    print("B", run(second, program))
    print("A", run(first, program))
