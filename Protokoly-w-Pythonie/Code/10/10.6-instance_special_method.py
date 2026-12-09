class Box:
    pass

box = Box()
box.__call__ = lambda: "działa tylko jako zwykły atrybut"
print(box.__call__())  # działa tylko jako zwykły atrybut
print(callable(box))   # False
