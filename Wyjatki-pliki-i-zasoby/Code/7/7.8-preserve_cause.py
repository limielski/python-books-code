import json


def decode(text):
    try:
        return json.loads(text)
    except json.JSONDecodeError as error:
        raise ValueError("Invalid training save") from error


try:
    decode("{")
except ValueError as error:
    print(str(error))
    print("Cause:", type(error.__cause__).__name__)
    print("Position:", error.__cause__.pos)
