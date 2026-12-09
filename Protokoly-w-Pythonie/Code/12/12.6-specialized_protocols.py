import os
from pathlib import Path

class TurnCount:
    def __init__(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Oczekiwano nieujemnej liczby całkowitej")
        self.value = value

    def __index__(self):
        return self.value

class LogPath:
    def __init__(self, filename):
        self.filename = filename

    def __fspath__(self):
        return os.fspath(Path("logs") / self.filename)

print(list(range(TurnCount(3))))  # [0, 1, 2]
print(Path(LogPath("application.log")).name)  # application.log
