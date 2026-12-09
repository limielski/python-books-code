from zespol import make_group


def main():
    group = make_group()
    print("Start:", len(group.members()))
    return group


if __name__ == "__main__":
    main()
