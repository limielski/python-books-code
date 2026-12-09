def read_position(values, index):
    if type(index) is not int:
        raise TypeError("index must be an int")
    if index < 0:
        raise ValueError("negative position")
    return values[index]


for index in (0, True, -1, 2):
    try:
        print(read_position(["U"], index))
    except (TypeError, ValueError, IndexError) as error:
        print(type(error).__name__)
