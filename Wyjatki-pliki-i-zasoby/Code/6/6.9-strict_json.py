import json


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result


def reject_constant(token):
    raise ValueError("nonstandard number")


text = '{"count": 2, "count": 5}'
print(json.loads(text))
for text in (text, '{"count": NaN}', '{"count": 2}'):
    try:
        data = json.loads(text, object_pairs_hook=unique_object,
                          parse_constant=reject_constant)
    except ValueError as error:
        print(str(error))
    else:
        print(data)
