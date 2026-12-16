readings = [10, 11, 12, 13, 14, 15]
print(readings[::2], readings[::-1])

normal_slice = readings[:]
normal_slice[1:3] = [20]
print(normal_slice)

alternating = readings[:]
alternating[::2] = [20, 22, 24]
print(alternating)
del alternating[::2]
print(alternating)
