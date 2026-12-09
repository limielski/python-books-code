__lazy_modules__ = ["t7r02_probe"]
import sys

print("Before import")
import t7r02_probe

print("After import:", "t7r02_probe" in sys.modules)
print("Reading:", t7r02_probe.read())
print("After use:", "t7r02_probe" in sys.modules)
