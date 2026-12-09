record = {"station": "A", "value": 12}
morning = [record]
evening = [record]
print(morning is evening, morning[0] is evening[0])
evening[0]["value"] = 15
print(morning)
evening[0] = {"station": "B", "value": 18}
print(morning, evening)
