import json

data = {1: (12, 15)}
text = json.dumps(data)
restored = json.loads(text)
print(text)
print(type(next(iter(restored))).__name__)
print(type(restored["1"]).__name__)
print(restored == data)

for value in ({1, 2}, b"ready"):
    try:
        json.dumps(value)
    except TypeError:
        print(type(value).__name__, "not supported")
