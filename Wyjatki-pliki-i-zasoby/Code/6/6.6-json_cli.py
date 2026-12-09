import json
import os
import subprocess
import sys

module = "json" if sys.version_info >= (3, 14) else "json.tool"
result = subprocess.run(
    [sys.executable, "-m", module],
    input='{"count":2}', capture_output=True, text=True,
    env={**os.environ, "PYTHON_COLORS": "0", "NO_COLOR": "1"},
    check=True,
)
print("Module:", module)
print(result.stdout, end="")
print("Equal:", json.loads(result.stdout) == {"count": 2})
