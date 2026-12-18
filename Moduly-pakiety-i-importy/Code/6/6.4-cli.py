import sys
from .calibration import calibrate


def main(args=None):
    if args is None:
        args = sys.argv[1:]
    raw = 40
    if "--raw" in args:
        print("Raw:", raw)
    else:
        print("Reading:", calibrate(raw))
