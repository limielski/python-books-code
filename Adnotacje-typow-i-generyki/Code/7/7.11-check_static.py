from collections import Counter
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import re
import subprocess
import sys


def main() -> int:
    root = Path(__file__).resolve().parent
    invalid = root / "types_bad.py"
    lines = invalid.read_text(encoding="utf-8").splitlines()
    expected = Counter(
        (invalid.name, number, code)
        for number, line in enumerate(lines, 1)
        if "# expect:" in line
        for code in line.split("# expect:", 1)[1].split()
    )
    with TemporaryDirectory() as work:
        config = Path(work) / "mypy.ini"
        config.write_text("[mypy]\n", encoding="utf-8")
        common = [
            sys.executable, "-m", "mypy", "--strict", "--no-incremental",
            "--cache-dir", os.devnull, "--no-sqlite-cache",
            "--config-file", str(config),
            "--no-error-summary", "--no-color-output",
            "--show-error-codes", "--python-version",
            f"{sys.version_info.major}.{sys.version_info.minor}",
        ]
        modules = [
            "types_ok.py", "sample_index.py",
            "sample_records.py", "validated_pipeline.py",
        ]
        good = subprocess.run(
            [*common, *modules], cwd=root,
            text=True, capture_output=True, timeout=30,
        )
        bad = subprocess.run(
            [*common, invalid.name], cwd=root,
            text=True, capture_output=True, timeout=30,
        )
    pattern = re.compile(r"^(.+?):(\d+): error: .* \[([\w-]+)\]$")
    found: Counter[tuple[str, int, str]] = Counter()
    unexpected: list[str] = []
    for line in bad.stdout.splitlines():
        match = pattern.fullmatch(line)
        if match:
            name, number, code = match.groups()
            found[name, int(number), code] += 1
        elif line:
            unexpected.append(line)
    if good.returncode != 0 or good.stdout.strip() or good.stderr.strip():
        print(good.stdout, good.stderr, file=sys.stderr)
        return 1
    if (
        bad.returncode != 1 or bad.stderr.strip()
        or unexpected or found != expected
    ):
        print("Braki:", expected - found, file=sys.stderr)
        print("Dodatkowe:", found - expected, file=sys.stderr)
        print(bad.stdout, bad.stderr, file=sys.stderr)
        return 1
    print(f"E13 OK; E14: {sum(found.values())} oczekiwanych błędów")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
