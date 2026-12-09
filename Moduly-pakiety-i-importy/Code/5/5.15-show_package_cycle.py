from importlib import import_module
import sys

if __name__ == "__main__":
    name = f"t7r05_bledny.{sys.argv[1]}"
    import_module(name)
