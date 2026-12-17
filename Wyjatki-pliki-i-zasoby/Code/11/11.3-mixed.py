from datetime import UTC, datetime

note = datetime(2026, 1, 15, 12)
record = datetime(2026, 1, 15, 12, tzinfo=UTC)
print(note == record)
try:
    print(note - record)
except TypeError:
    print("Brakuje informacji o ustawieniu zegara")
