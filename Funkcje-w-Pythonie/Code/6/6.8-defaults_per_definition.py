def make_recorder():
    def record(value, readings=[]):
        readings.append(value)
        return readings

    return record


first_recorder = make_recorder()
second_recorder = make_recorder()

first = first_recorder(3)
second = second_recorder(3)
print("Ta sama zawartość:", first == second)
print("Wspólny obiekt:", first is second)

again = first_recorder(6)
print("Pierwszy dziennik:", first)
print("Drugi dziennik:", second)
print("Ponownie ten sam obiekt:", first is again)
