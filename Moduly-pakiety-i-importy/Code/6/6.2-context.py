from pathlib import Path


def show():
    print("Name:", __name__)
    if __spec__ is None:
        print("Spec: None")
        print("Parent: None")
    else:
        print("Spec:", __spec__.name)
        print("Parent:", __spec__.parent)
    print("File:", Path(__file__).name)


if __name__ == "__main__":
    show()
