from pathlib import Path
import sys


def main():
    cwd = Path.cwd()
    source = Path(__file__).resolve().parent
    first = Path(sys.path[0]).resolve() if sys.path else None
    print("Cwd is source dir:", cwd == source)
    print("First is cwd:", first == cwd)
    print("First is source dir:", first == source)


if __name__ == "__main__":
    main()
