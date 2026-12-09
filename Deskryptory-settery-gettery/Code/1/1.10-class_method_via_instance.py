class Panel:
    @classmethod
    def describe(cls):
        return cls.__name__


panel = Panel()
print(Panel.describe())  # Panel
print(panel.describe())    # Panel
