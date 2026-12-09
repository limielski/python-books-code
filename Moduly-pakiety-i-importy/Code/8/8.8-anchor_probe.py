import warnings
from importlib.resources import files


def main():
    print("Positional:", files("t7r08_lab").is_dir())
    print("Anchor:", files(anchor="t7r08_lab").is_dir())
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always", DeprecationWarning)
        try:
            old = files(package="t7r08_lab")
        except TypeError:
            print("Package: TypeError")
        else:
            deprecated = any(
                issubclass(w.category, DeprecationWarning)
                for w in caught
            )
            print("Package:", old.is_dir(), deprecated)


if __name__ == "__main__":
    main()
