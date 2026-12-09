class SampleBuffer:
    def __init__(self, items):
        self.items = list(items)

    def __len__(self):
        return len(self.items)


buffer = SampleBuffer(["Czujnik", "Miernik"])

print(len(buffer))  # 2
print(buffer)       # Domyślna reprezentacja obiektu

# for item in buffer:
#     print(item)      # TypeError: obiekt nie jest iterowalny
