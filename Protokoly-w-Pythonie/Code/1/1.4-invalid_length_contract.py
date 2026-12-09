class BrokenBatch:
    def __len__(self):
        return "dwa urządzenia"


batch = BrokenBatch()

try:
    print(len(batch))
except TypeError as error:
    print(type(error).__name__)
    # TypeError
