print(hash((1, 2)) == hash((1, 2)))
try:
    hash((1, [2]))
except TypeError:
    print("Element niehashowalny")
