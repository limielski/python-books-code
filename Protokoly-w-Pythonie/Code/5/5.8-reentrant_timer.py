import time


class ReentrantTimer:
    def __init__(self):
        self._starts = []

    def __enter__(self):
        self._starts.append(time.perf_counter())
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        start = self._starts.pop()
        elapsed = time.perf_counter() - start
        depth = len(self._starts)
        indent = "  " * depth
        print(f"{indent}[Poziom {depth}] Czas wykonania: {elapsed:.4f} s")
        return False


timer = ReentrantTimer()
with timer:
    time.sleep(0.05)
    with timer:
        time.sleep(0.02)
