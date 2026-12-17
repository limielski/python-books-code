from time import perf_counter

start = perf_counter()
result = sum(range(100000))
stop = perf_counter()
print(result)
print(stop - start)
