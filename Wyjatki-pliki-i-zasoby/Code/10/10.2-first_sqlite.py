from contextlib import closing
import sqlite3

with closing(sqlite3.connect(":memory:", autocommit=True)) as con:
    con.execute("""
        CREATE TABLE readings (
            number INTEGER PRIMARY KEY,
            millivolts INTEGER NOT NULL
        )
    """)

    insert = """
        INSERT INTO readings (number, millivolts)
        VALUES (?, ?)
    """
    con.execute(insert, (1, 710))
    con.execute(insert, (2, 735))

    query = "SELECT number, millivolts FROM readings WHERE number = ?"
    cursor = con.execute(query, (2,))
    row = cursor.fetchone()
    print("Odczyt 2:", row)

    cursor = con.execute(query, (3,))
    row = cursor.fetchone()
    print("Odczyt 3:", row)
