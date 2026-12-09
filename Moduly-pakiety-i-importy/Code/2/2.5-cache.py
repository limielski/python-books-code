import sys

print("Before:", "t7r02_probe" in sys.modules)
import t7r02_probe as first
import t7r02_probe as second

print("After:", "t7r02_probe" in sys.modules)
print("Same:", first is second)
print("Cache:", first is sys.modules["t7r02_probe"])
