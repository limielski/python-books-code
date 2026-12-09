def classify(record):
    match record:
        case ("odczyt", station, value):
            return f"{station}: {value}"
        case {"station": station,
              "value": value, "unit": unit} if unit == "V":
            return f"{station}: {value} V"
        case _:
            return "Nieznany zapis"


print(classify(("odczyt", "A", 12)))
print(classify(["odczyt", "A", 12]))
print(classify({"station": "A", "value": 12, "unit": "V", "number": 3}))
print(classify({"station": "A", "value": 12, "unit": "A"}))
print(classify({"station": "A", "value": 12}))
print(classify("odczyt A 12"))
