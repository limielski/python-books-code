import argparse
from contextlib import closing
import csv
from pathlib import Path
import sqlite3
import sys

SCHEMA = Path(__file__).with_name("schema.sql")
INSERT_READING = """
    INSERT INTO readings (station_code, number, millivolts)
    VALUES (?, ?, ?)
"""
LATEST = """
    SELECT number, millivolts
    FROM readings
    WHERE station_code = :station
    ORDER BY number DESC
    LIMIT :limit
"""


def parse_arguments():
    parser = argparse.ArgumentParser(description="Ewidencja pomiarów")
    parser.add_argument("--db", type=Path, default=Path("measurements.db"))
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init")
    commands.add_parser("seed")
    add = commands.add_parser("add")
    add.add_argument("station")
    add.add_argument("number", type=int)
    add.add_argument("millivolts", type=int)
    load = commands.add_parser("import")
    load.add_argument("file", type=Path)
    latest = commands.add_parser("list")
    latest.add_argument("station")
    latest.add_argument("--limit", type=int, default=5)
    options = parser.parse_args()
    if options.command == "list" and options.limit < 1:
        parser.error("--limit musi być dodatni")
    return options


def read_batch(path):
    rows = []
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        if next(reader, None) != ["station", "number", "millivolts"]:
            raise ValueError("CSV wymaga nagłówka station,number,millivolts")
        for record in reader:
            if len(record) != 3:
                raise ValueError(f"Wiersz {reader.line_num}: wymagane trzy pola")
            station, number_text, millivolts_text = record
            try:
                number = int(number_text)
                millivolts = int(millivolts_text)
            except ValueError as error:
                raise ValueError(
                    f"Wiersz {reader.line_num}: oczekiwano liczb całkowitych"
                ) from error
            rows.append((station, number, millivolts))
    return rows


def seed(con):
    con.executemany(
        "INSERT INTO stations (code, name) VALUES (?, ?)",
        [("A", "Hala"), ("B", "Pracownia im. O'Briena")],
    )
    con.executemany(
        INSERT_READING, [("A", 1, 710), ("A", 2, 735), ("B", 1, 698)]
    )


def run(options):
    create = options.command == "init"
    if create:
        target = options.db
        schema = SCHEMA.read_text(encoding="utf-8")
    else:
        # Tylko init ma prawo utworzyć plik.
        target = options.db.resolve().as_uri() + "?mode=rw"
    if options.command == "import":
        batch = read_batch(options.file)

    with closing(sqlite3.connect(target, uri=not create, autocommit=True)) as con:
        # Kontrolę kluczy obcych włączamy przed rozpoczęciem transakcji.
        con.execute("PRAGMA foreign_keys = ON")
        if con.execute("PRAGMA foreign_keys").fetchone() != (1,):
            raise sqlite3.OperationalError("Brak możliwości włączenia kluczy obcych")
        con.autocommit = False

        if options.command == "list":
            params = {"station": options.station, "limit": options.limit}
            rows = con.execute(LATEST, params).fetchall()
            for number, millivolts in rows:
                print(f"{options.station} #{number}: {millivolts} mV")
            if not rows:
                print("Brak pomiarów.")
            return

        # Wyjątek musi opuścić ten blok, aby wycofać zapisy.
        with con:
            if create:
                con.executescript(schema)
                message = "Schemat gotowy."
            elif options.command == "seed":
                seed(con)
                message = "Zapisano 2 stanowiska i 3 pomiary."
            elif options.command == "add":
                con.execute(
                    INSERT_READING,
                    (options.station, options.number, options.millivolts),
                )
                message = "Zapisano 1 pomiar."
            else:
                con.executemany(INSERT_READING, batch)
                message = f"Zapisano pomiary z CSV: {len(batch)}."
        print(message)


def main():
    options = parse_arguments()
    try:
        run(options)
    except sqlite3.IntegrityError as error:
        print(f"Odrzucono zapis: {error}", file=sys.stderr)
        return 1
    except (sqlite3.Error, OSError, csv.Error, ValueError, OverflowError) as error:
        print(f"Błąd: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
