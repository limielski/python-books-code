class Panel:
    def greet(self):
        return "Witaj!"


panel = Panel()
bound = panel.greet

print(bound())                  # Witaj!
print(bound.__self__ is panel)   # True
print(bound.__func__ is Panel.greet)  # True
