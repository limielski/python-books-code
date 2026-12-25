import sys
value = 0.123456
if sys.version_info >= (3, 14):
    result = format(value, ".6_f")
else:
    left, right = format(value, ".6f").split(".")
    result = left + "." + right[:3] + "_" + right[3:]
if result != "0.123_456":
    raise AssertionError("Niepoprawne grupowanie cyfr")
print("OK")
