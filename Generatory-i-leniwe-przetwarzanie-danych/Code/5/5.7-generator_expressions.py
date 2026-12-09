values = [2, 4, 6, 8]
selected = (x for x in values if x > 3)
squared = (x * x for x in selected)
print(next(squared))
