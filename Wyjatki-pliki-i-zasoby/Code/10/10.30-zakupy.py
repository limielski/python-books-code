import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:", autocommit=True)) as con:
    con.execute("""
        CREATE TABLE zakupy (
            id INTEGER PRIMARY KEY,
            produkt TEXT NOT NULL,
            sztuki INTEGER NOT NULL
        )
    """)
    pozycja = (1, "mleko", 2)
    con.execute(
        "INSERT INTO zakupy (id, produkt, sztuki) VALUES (?, ?, ?)",
        pozycja,
    )
    odczyt = "SELECT produkt, sztuki FROM zakupy WHERE id = ?"
    print("Po dodaniu:", con.execute(odczyt, (1,)).fetchone())
    con.execute("UPDATE zakupy SET sztuki = ? WHERE id = ?", (3, 1))
    print("Po zmianie:", con.execute(odczyt, (1,)).fetchone())
    con.execute("DELETE FROM zakupy WHERE id = ?", (1,))
    print("Po usunieciu:", con.execute(odczyt, (1,)).fetchone())
