class ManagedFile:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        print(f"[1. __enter__] Otwieram zasób: {self.filename}")
        self.file = open(self.filename, self.mode, encoding="utf-8")
        return self.file  # Ten obiekt trafi po słowie 'as'

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"[3. __exit__] Zamykam zasób: {self.filename}")
        if self.file:
            self.file.close()
        return False


with ManagedFile("dziennik.txt", "a") as f:
    print("[2. Wnętrze with] Zapisuję wpis...")
    f.write("Zakończono pomiar.\n")
