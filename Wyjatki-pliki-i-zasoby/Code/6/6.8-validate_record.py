import json


def validate(record):
    if type(record) is not dict:
        raise TypeError("expected object")
    if set(record) != {"count"}:
        raise ValueError("unexpected fields")
    if type(record["count"]) is not int:
        raise TypeError("expected integer")
    if record["count"] < 0:
        raise ValueError("negative count")


for text in ('{"count": 2}', '{"count": true}',
             '{"count": -1}', '{}', '[]', '{"count":'):
    try:
        record = json.loads(text)
        validate(record)
    except (TypeError, ValueError) as error:
        print(type(error).__name__)
    else:
        print("Accepted:", record["count"])
