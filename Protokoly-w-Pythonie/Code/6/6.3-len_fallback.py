class SampleBuffer:
    def __init__(self, items=()):
        self.items = list(items)

    def __len__(self):
        return len(self.items)

buffer = SampleBuffer()
print(len(buffer))   # 0
print(bool(buffer))  # False
buffer.items.append("łuk")
print(bool(buffer))  # True
