from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

PROJECT = Path(__file__).resolve().parent
SCRIPT = PROJECT / "measurements.py"


def call(db, *args, status=0):
    command = [sys.executable, "-W", "error", str(SCRIPT), "--db", str(db)]
    command.extend(args)
    result = subprocess.run(
        command, cwd=PROJECT, capture_output=True, text=True, timeout=10
    )
    assert result.returncode == status, (args, result.stderr)
    return result


def readings(db, station, limit=20):
    return call(db, "list", station, "--limit", str(limit)).stdout.splitlines()


with TemporaryDirectory() as directory:
    database = Path(directory) / "pomiar próbny.db"

    call(database, "list", "A", status=1)
    assert not database.exists()
    call(database, "init")
    assert database.is_file()
    call(database, "seed")
    call(database, "init")
    assert readings(database, "A") == ["A #2: 735 mV", "A #1: 710 mV"]
    assert readings(database, "B") == ["B #1: 698 mV"]
    print("OK: schemat, dane początkowe i ponowne otwarcie")

    call(database, "add", "A", "3", "740")
    call(database, "import", "batch.csv")
    before_a = readings(database, "A")
    before_b = readings(database, "B")
    assert before_a == ["A #4: 748 mV", "A #3: 740 mV", "A #2: 735 mV", "A #1: 710 mV"]
    assert before_b == ["B #2: 702 mV", "B #1: 698 mV"]
    assert readings(database, "A", 2) == before_a[:2]
    print("OK: pojedynczy wpis, import, sortowanie i limit")

    error = call(database, "import", "rejected-batch.csv", status=1)
    assert "Odrzucono zapis:" in error.stderr
    assert readings(database, "A") == before_a
    assert readings(database, "B") == before_b
    print("OK: nowy proces potwierdził wycofanie całej partii")

    for arguments in [("Z", "1", "710"), ("A", "0", "710"), ("A", "5", "-1")]:
        result = call(database, "add", *arguments, status=1)
        assert "Odrzucono zapis:" in result.stderr
    result = call(database, "add", "A", "5", str(2**63), status=1)
    assert "Błąd:" in result.stderr
    assert readings(database, "A") == before_a
    assert readings(database, "Z") == ["Brak pomiarów."]
    print("OK: klucz obcy i ograniczenia liczb")
