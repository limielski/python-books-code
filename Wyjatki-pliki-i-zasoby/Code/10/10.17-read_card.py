import json
from datetime import date

text = '{"name": "B", "due": "2028-01-02"}'
card = json.loads(text)
due = date.fromisoformat(card["due"])
print(due.year)
print((due - date(2028, 1, 1)).days)
