import json
import sys


def convert_arrays(value):
    if isinstance(value, list):
        return tuple(convert_arrays(item) for item in value)
    if isinstance(value, dict):
        return {key: convert_arrays(item)
                for key, item in value.items()}
    return value


text = '{"points": [[1, 2], [3, 4]]}'
if sys.version_info >= (3, 15):
    result = json.loads(text, array_hook=tuple)
    print("array_hook")
else:
    result = convert_arrays(json.loads(text))
    print("recursive conversion")

print(result)
print(type(result["points"]).__name__)
print(type(result["points"][0]).__name__)
