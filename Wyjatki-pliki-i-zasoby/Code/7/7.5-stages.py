import json


def read_count(raw):
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return "encoding", None
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return "syntax", None
    if type(data) is not dict or set(data) != {"count"}:
        return "invalid", None
    count = data["count"]
    if type(count) is not int or count < 0:
        return "invalid", None
    return "ok", count


for raw in (b"\xff", b"{", b"{}", b'{"count": true}',
            b'{"count": 0}'):
    print(read_count(raw))
