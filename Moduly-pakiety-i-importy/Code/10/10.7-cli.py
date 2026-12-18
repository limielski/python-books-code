import argparse

from .measurement import measure
from .settings import make_meter


def main(args=None):
    parser = argparse.ArgumentParser(description="Laboratorium pomiarowe")
    parser.add_argument("--summary", action="store_true", help="pokaż średnią")
    parser.add_argument("--total", action="store_true", help="pokaż sumę")
    parser.add_argument(
        "--extra-reading",
        action="store_true",
        help="dopisz trzeci pomiar",
    )
    options = parser.parse_args(args)
    meter = make_meter()
    for line in measure(meter, [40, 41]):
        print(line)
    if options.summary or options.total:
        from . import report
        if options.summary:
            print(report.summary(meter))
        if options.total:
            print(report.total(meter))
    if options.extra_reading:
        for line in measure(meter, [50]):
            print(line)


if __name__ == "__main__":
    main()
