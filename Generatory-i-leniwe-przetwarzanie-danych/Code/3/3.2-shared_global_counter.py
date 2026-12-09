number = 0

def read_one(source):
    global number
    value = next(source)
    number += 1
    return number, value

left = iter(["a", "b"])
right = iter(["x", "y"])
print(read_one(left))
print(read_one(right))
