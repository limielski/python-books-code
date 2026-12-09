import sys
import sysconfig

print("Interpreter:", sys.executable)
print("Prefix:", sys.prefix)
print("Base:", sys.base_prefix)
print("Virtual:", sys.prefix != sys.base_prefix)
print("Purelib:", sysconfig.get_path("purelib"))
