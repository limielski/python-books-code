import math

print(math.isclose(10, 11, rel_tol=0.01))
print(math.isclose(10000, 10001, rel_tol=0.01))
print(math.isclose(0, 0.0002, rel_tol=0.01))
print(math.isclose(0, 0.0002, rel_tol=0.01, abs_tol=0.001))
