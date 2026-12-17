import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory

later = "2026-10-25T01:30:00.000000+00:00"
earlier = "2026-10-25T00:30:00.000000+00:00"

with TemporaryDirectory() as folder:
    path = Path(folder) / "times.db"
    with closing(sqlite3.connect(path, autocommit=False)) as db:
        db.execute("CREATE TABLE events (at_utc TEXT NOT NULL)")
        db.execute("INSERT INTO events VALUES (?)", (later,))
        db.execute("INSERT INTO events VALUES (?)", (earlier,))
        db.commit()

    with closing(sqlite3.connect(path)) as db:
        rows = db.execute("SELECT at_utc FROM events ORDER BY at_utc")
        first, second = rows.fetchall()

a = datetime.fromisoformat(first[0])
b = datetime.fromisoformat(second[0])
print(a)
print(b)
print(b - a)
