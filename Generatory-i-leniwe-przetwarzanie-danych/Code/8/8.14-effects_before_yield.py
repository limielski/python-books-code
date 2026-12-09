def entries(trace):
    trace.append("A")
    yield 1
    trace.append("B")
    raise ValueError("błąd")

trace = []
stream = entries(trace)
print(next(stream))

try:
    next(stream)
except ValueError:
    pass

print(trace)
