from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    source = Path(folder) / "state"
    backup = Path(folder) / "state.bak"
    source.write_bytes(b"old")
    with open(backup, "xb") as file:
        file.write(source.read_bytes())
    source.write_bytes(b"new")
    try:
        with open(backup, "xb") as file:
            file.write(source.read_bytes())
    except FileExistsError:
        print("Backup already exists")
    print("Source:", source.read_bytes())
    print("Backup:", backup.read_bytes())
