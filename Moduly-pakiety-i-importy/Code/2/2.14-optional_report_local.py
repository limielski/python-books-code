import sys
from zespol import make_group


def main(show_report=False):
    group = make_group()
    print("Start:", len(group.members()))
    if show_report:
        from raport import render
        print(render(group))
    return group


if __name__ == "__main__":
    main("--report" in sys.argv[1:])
