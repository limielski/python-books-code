from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree.ElementTree import iterparse


def first_reading(source):
    with closing(iterparse(source)) as events:
        for _, element in events:
            if element.tag == "reading":
                return int(element.text)
    return None


with TemporaryDirectory() as directory:
    path = Path(directory) / "readings.xml"
    path.write_text(
        "<readings><reading>7</reading><reading>11</reading></readings>",
        encoding="utf-8",
    )
    print("Otwiera biblioteka:", first_reading(path))
    with path.open("rb") as stream:
        print("Otwiera wywołujący:", first_reading(stream))
        print("Po zamknięciu iteratora:", stream.closed)
    print("Po wyjściu z with pliku:", stream.closed)
