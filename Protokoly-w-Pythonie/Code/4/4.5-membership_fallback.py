class Names:
    def __getitem__(self, index):
        return ("Ada", "Borys")[index]

print("Borys" in Names())
print("Mira" in Names())
