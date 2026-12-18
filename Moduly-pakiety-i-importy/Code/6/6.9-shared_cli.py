from argparse import ArgumentParser

from .serwis import start

def main(argv=None):
    parser = ArgumentParser(prog="serwis")
    if hasattr(parser, "suggest_on_error"):
        parser.suggest_on_error = True

    parser.add_argument("--station", action="store_true")
    parser.add_argument("--group", action="store_true")
    parser.add_argument("--layout", choices=("lines", "joined"), default="lines")
    options = parser.parse_args(argv)
    if options.layout == "joined":
        lines = []
        start(options.station, options.group, write=lines.append)
        print(" / ".join(lines))
    else:
        start(options.station, options.group)
    return 0
