from t7r08_lab import relative_data, adjacent_data, package_data


def main():
    for label, reader in (
        ("CWD", relative_data.load_data),
        ("File", adjacent_data.load_data),
        ("Resource", package_data.load_data),
    ):
        try:
            data = reader()
        except FileNotFoundError:
            print(label + ": missing")
        else:
            print(f"{label}: {data['station']} {40 + data['offset']}")


if __name__ == "__main__":
    main()
