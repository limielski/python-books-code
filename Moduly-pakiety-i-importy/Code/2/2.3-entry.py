from pathlib import Path

print("Define:", __name__)


def main():
    print("Source:", Path(__file__).name)
    print("Start")


if __name__ == "__main__":
    main()
