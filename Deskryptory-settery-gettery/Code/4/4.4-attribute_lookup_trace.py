class Announcer:
    def __get__(self, instance, owner):
        print("Deskryptor: wykonuję __get__")
        return 100


class Panel:
    charge = Announcer()

    def __getattribute__(self, name):
        print("Obiekt: szukam", name)
        return super().__getattribute__(name)


panel = Panel()
print(panel.charge)
# Obiekt: szukam charge
# Deskryptor: wykonuję __get__
# 100
