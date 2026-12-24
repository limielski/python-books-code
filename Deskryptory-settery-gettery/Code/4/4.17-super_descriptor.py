class Greeting:
    def __get__(self, instance, owner):
        print("Deskryptor z klasy bazowej")
        return "Panel połączony."


class Device:
    message = Greeting()


class Panel(Device):
    def show(self):
        return super().message


print(Panel().show())
# Deskryptor z klasy bazowej
# Panel połączony.
