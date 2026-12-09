from contextlib import ExitStack
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    root = Path(folder)
    paths = [root / "a.txt", root / "b.txt"]
    for path in paths:
        path.write_text(path.stem, encoding="utf-8")
    files = []
    try:
        with ExitStack() as stack:
            for path in paths + [root / "absent.txt"]:
                files.append(stack.enter_context(
                    open(path, encoding="utf-8")
                ))
    except FileNotFoundError:
        print("Third open failed")
    print("Closed:", [file.closed for file in files])
    with ExitStack() as stack:
        files = [stack.enter_context(
            open(path, encoding="utf-8")
        ) for path in paths]
        print([file.read() for file in files])
    print("Closed:", [file.closed for file in files])
