# Python 3.15+
import sys

print("Before import")
lazy import t7r02_probe
lazy from t7r02_probe import read

print("After import:", "t7r02_probe" in sys.modules)
print("Reading:", t7r02_probe.read())
print("After use:", "t7r02_probe" in sys.modules)
print("Same function:", read is t7r02_probe.read)
