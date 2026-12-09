class SampleBuffer:
    def __init__(self):
        self.items = []

buffer = SampleBuffer()
print(bool(buffer))       # True
print(bool(buffer.items)) # False
if buffer:
    print("Pokazuję przedmioty")  # Ten napis zostanie wypisany!
