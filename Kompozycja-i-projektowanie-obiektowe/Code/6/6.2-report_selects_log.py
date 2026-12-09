class ConsoleLog:
    def write(self, message):
        print(message)


class ModeReport:
    def __init__(self, mode):
        if mode == "memory":
            self.log = MemoryLog()
        elif mode == "console":
            self.log = ConsoleLog()
        else:
            raise ValueError("unknown log")

    def publish(self, value):
        self.log.write(f"Temperatura: {value} C")
