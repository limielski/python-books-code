import json
from datetime import date

due = date(2028, 1, 2)
card = {"name": "B", "due": due.isoformat()}
text = json.dumps(card)
print(text)
