def remaining(available, required=3):
    return available - required


print(remaining(7, 4))
print(remaining(4, 7))
print(remaining(required=4, available=7))
print(remaining(available=7))
print(remaining(available=7, required=6))
print(remaining(available=7))
