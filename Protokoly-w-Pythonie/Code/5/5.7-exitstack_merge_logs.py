from contextlib import ExitStack
import os
from pathlib import Path
from tempfile import TemporaryDirectory


def merge_logs(filenames, output_path):
    target = Path(output_path)
    sources = [Path(name) for name in filenames]
    if not sources:
        raise ValueError("Brak plików do scalenia")
    if target.exists() and any(target.samefile(p) for p in sources):
        raise ValueError("Plik wynikowy jest też wejściem")

    with TemporaryDirectory(dir=target.parent) as directory:
        pending = Path(directory) / "merged.txt"
        with ExitStack() as stack:
            streams = [
                stack.enter_context(p.open(encoding="utf-8"))
                for p in sources
            ]
            with pending.open("x", encoding="utf-8") as output:
                for stream in streams:
                    for line in stream:
                        output.write(line)
        os.replace(pending, target)


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        root = Path(directory)
        first, second = root / "a.txt", root / "b.txt"
        target = root / "wynik.txt"
        first.write_text("Pomiar A\n", encoding="utf-8")
        second.write_text("Pomiar B\n", encoding="utf-8")
        merge_logs([first, second], target)
        print(target.read_text(encoding="utf-8"), end="")
