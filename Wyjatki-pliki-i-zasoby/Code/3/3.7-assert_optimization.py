import subprocess
import sys

# Ustalony fragment edukacyjny, nie kod od uzytkownika.
source = """def bad(n):
    assert n > 0, "positive amount required"
    return n

def good(n):
    if n <= 0:
        raise ValueError("positive amount required")
    return n

print("__debug__:", __debug__)
for function in (bad, good):
    try:
        print(function.__name__, function(-1))
    except (AssertionError, ValueError) as error:
        print(function.__name__, type(error).__name__)
"""

for flags in ([], ["-O"]):
    result = subprocess.run(
        [sys.executable, "-E", *flags, "-c", source],
        capture_output=True, text=True, check=True, timeout=10,
    )
    print(result.stdout, end="")
