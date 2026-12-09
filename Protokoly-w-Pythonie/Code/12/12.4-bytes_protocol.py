class Message:
    def __init__(self, sender, content):
        self.sender = sender
        self.content = content

    def __bytes__(self):
        text = f"{self.sender}:{self.content}"
        return text.encode("utf-8")

message = Message("Stanowisko A", "Witaj")
payload = bytes(message)
print(payload.decode("utf-8"))  # Stanowisko A:Witaj
