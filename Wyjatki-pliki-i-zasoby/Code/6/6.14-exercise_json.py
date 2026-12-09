import json


def read_count(text):
    data = json.loads(text)
    if type(data) is not dict or set(data) != {"count"}:
        raise ValueError("unexpected document")
    count = data["count"]
    if type(count) is not int:
        raise TypeError("expected int")
    if count < 0:
        raise ValueError("negative count")
    return count


for text in ('{"count": 0}', '{"count": false}', '{"count": -1}'):
    try:
        print(read_count(text))
    except (TypeError, ValueError) as error:
        print(type(error).__name__)
