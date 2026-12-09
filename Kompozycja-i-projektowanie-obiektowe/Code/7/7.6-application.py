from organizer import publish


class ConsoleWriter:
    def write(self, text):
        print(text)


if __name__ == "__main__":
    publish(ConsoleWriter(), "Gotowe")
