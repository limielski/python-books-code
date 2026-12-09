# Python 3.15+
lazy import t7r02_absent_module

print("Before use")
try:
    t7r02_absent_module.read()
except ImportError:
    print("Import failed at use")
