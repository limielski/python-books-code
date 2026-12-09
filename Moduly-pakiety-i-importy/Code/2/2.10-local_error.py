def measure():
    import t7r02_absent_module
    return t7r02_absent_module.read()


print("Before use")
try:
    measure()
except ImportError:
    print("Import failed at use")
