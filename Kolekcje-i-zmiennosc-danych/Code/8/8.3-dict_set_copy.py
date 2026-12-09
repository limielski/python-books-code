record = {"values": [12, 15]}
other = record.copy()
other["values"].append(18)
other["unit"] = "V"
print(record, other)
codes = {"A", "B"}
new_codes = codes.copy()
new_codes.add("C")
print(sorted(codes), sorted(new_codes))
