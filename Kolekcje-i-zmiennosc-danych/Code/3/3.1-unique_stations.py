visits = ["B", "A", "B", "C", "A"]
unique_list = []
for station in visits:
    if station not in unique_list:
        unique_list.append(station)

unique_set = set(visits)
print(visits)
print(unique_list)
print(len(unique_set))
print(sorted(unique_set))
