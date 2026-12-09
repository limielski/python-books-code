from contextlib import closing
import sqlite3

with closing(sqlite3.connect(":memory:", autocommit=False)) as con:
    with con:
        con.execute(
            "CREATE TABLE readings ("
            "number INTEGER PRIMARY KEY, millivolts INTEGER NOT NULL)"
        )
        con.execute(
            "INSERT INTO readings (number, millivolts) VALUES (?, ?)",
            (1, 710),
        )
        con.execute(
            "INSERT INTO readings (number, millivolts) VALUES (?, ?)",
            (2, 735),
        )

    query = "SELECT number, millivolts FROM readings WHERE number = ?"
    print("Odczyt 2:", con.execute(query, (2,)).fetchone())
    print("Odczyt 3:", con.execute(query, (3,)).fetchone())
