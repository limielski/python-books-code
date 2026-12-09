import json

def check_version(text):
    d = json.loads(text)
    if type(d) is not dict or type(d.get("version")) is not int or d["version"] != 1:
        raise ValueError("version")
    return d

print(check_version('{"version": 1}'))
try:
    check_version('{"version": 2}')
except ValueError:
    print("rejected")
