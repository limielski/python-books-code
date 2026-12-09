import sys

try:
    import cycle_a
except ImportError as exc:
    if exc.name != "cycle_a" or "base" not in str(exc):
        raise
    print("ImportError: base not ready")
    print("A in cache:", "cycle_a" in sys.modules)
    print("B in cache:", "cycle_b" in sys.modules)
else:
    raise AssertionError("Expected import failure")
