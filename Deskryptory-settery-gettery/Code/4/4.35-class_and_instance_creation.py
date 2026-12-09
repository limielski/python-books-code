class Model:
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        print("Powstała klasa:", cls.__name__)

    def __init__(self):
        print("Powstał obiekt:", type(self).__name__)


class Panel(Model):
    pass


print("Tworzę pierwszy panel")
p1 = Panel()
print("Tworzę drugi panel")
p2 = Panel()
