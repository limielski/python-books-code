from contextlib import ExitStack, contextmanager
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory


@contextmanager
def resource(log, name, *, fail=False):
    log.append(f"otwieranie {name}")
    if fail:
        raise OSError(name)
    try:
        yield
    finally:
        log.append(f"zamknięcie {name}")


def save_config(path, limit, *, before_commit=lambda: None):
    if type(limit) is not int or limit <= 0:
        raise ValueError("Limit musi być dodatnią liczbą całkowitą")
    payload = json.dumps({"schema": 1, "limit": limit}) + "\n"

    with TemporaryDirectory(dir=path.parent) as staging:
        pending = Path(staging) / "config.json"
        with pending.open("x", encoding="utf-8") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        before_commit()
        os.replace(pending, path)


def reject_commit():
    raise RuntimeError("Zapis przerwany przed podmianą")


with TemporaryDirectory() as directory:
    target = Path(directory) / "config.json"
    save_config(target, 10)
    original = target.read_bytes()
    try:
        save_config(target, 20, before_commit=reject_commit)
    except RuntimeError as error:
        print(error)
    else:
        raise AssertionError("Nie wystąpił oczekiwany błąd")
    after_failure = target.read_bytes()
    if after_failure != original or list(target.parent.iterdir()) != [target]:
        raise AssertionError("Zmieniono plik lub nie usunięto kopii")
    save_config(target, 20)
    saved = json.loads(target.read_text(encoding="utf-8"))
    if saved["limit"] != 20:
        raise AssertionError("Nie zapisano nowego limitu")
    print("Podmieniono pełny dokument")

log = []
with ExitStack() as stack:
    stack.enter_context(resource(log, "A"))
    stack.enter_context(resource(log, "B"))
assert log[-2:] == ["zamknięcie B", "zamknięcie A"]

log = []
try:
    with ExitStack() as stack:
        stack.enter_context(resource(log, "A"))
        stack.enter_context(resource(log, "B", fail=True))
except OSError:
    assert log == ["otwieranie A", "otwieranie B", "zamknięcie A"]
else:
    raise AssertionError("Oczekiwano błędu podczas otwierania B")
