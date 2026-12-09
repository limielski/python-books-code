stations = ["A", "B"]
hours = [8, 12, 16]
slots = [(station, hour)
         for station in stations
         for hour in hours]
print(slots)
print([(station, hour)
       for station in stations
       for hour in hours if hour >= 12])
