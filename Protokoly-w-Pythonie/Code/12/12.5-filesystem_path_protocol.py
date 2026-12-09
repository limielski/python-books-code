import os
from pathlib import Path

class SaveDirectory:
    def __init__(self, root, device_name):
        self.path = Path(root) / device_name

    def __fspath__(self):
        return os.fspath(self.path)

save_dir = SaveDirectory("saves", "Stanowisko A")
print(os.fspath(save_dir))  # saves/Stanowisko A (na systemie POSIX)
print(Path(save_dir).name)  # Stanowisko A
