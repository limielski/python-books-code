from pathlib import Path
import sys

from t7r08_lab.package_data import load_data


def export_reading(destination):
    data = load_data()
    text = f"{data['station']}: {40 + data['offset']}\n"
    with Path(destination).open("x", encoding="utf-8") as file:
        file.write(text)


if __name__ == "__main__":
    export_reading(sys.argv[1])
