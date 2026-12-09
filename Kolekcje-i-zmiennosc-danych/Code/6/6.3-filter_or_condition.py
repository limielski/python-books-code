readings = [12, 0, 15, 0]
selected = [value for value in readings if value > 0]
labels = ["dodatni" if value > 0 else "zero"
          for value in readings]
print(selected)
print(labels)
print(len(selected), len(labels))
