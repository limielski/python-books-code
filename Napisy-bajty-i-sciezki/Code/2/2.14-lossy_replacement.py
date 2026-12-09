a = b"\xff".decode("utf-8", errors="replace")
b = b"\xfe".decode("utf-8", errors="replace")

print(a == b)
print(f"U+{ord(a):04X}")
