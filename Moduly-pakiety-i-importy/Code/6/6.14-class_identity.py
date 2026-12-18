class Reading:
    pass


if __name__ == "__main__":
    from lab.probe import Reading as ImportedReading

    print(Reading.__module__, ImportedReading.__module__)
    print(Reading is ImportedReading)
