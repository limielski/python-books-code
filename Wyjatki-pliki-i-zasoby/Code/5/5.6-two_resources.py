from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    source = Path(folder) / "source.txt"
    target = Path(folder) / "target.txt"
    source.write_text("ready", encoding="utf-8")
    with (
        open(source, encoding="utf-8") as reader,
        open(target, "w", encoding="utf-8") as writer,
    ):
        writer.write(reader.read())
    print("Both closed:", reader.closed, writer.closed)
    print(target.read_text(encoding="utf-8"))
    try:
        with (
            open(source, encoding="utf-8") as first,
            open(source.parent / "absent.txt", encoding="utf-8"),
        ):
            print("Not reached")
    except FileNotFoundError:
        print("First closed:", first.closed)
