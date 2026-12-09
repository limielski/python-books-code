class MeasurementStation:
    records = [42]


first = MeasurementStation()
second = MeasurementStation()
private = MeasurementStation()

first.records += [58]
print("Po +=:", first.records, second.records)
print("Atrybut instancji:", "records" in vars(first))
print("Ta sama lista:", first.records is second.records)

private.records = private.records + [63]
print("Po przypisaniu sumy:", private.records, MeasurementStation.records)
print("Ta sama lista:", private.records is MeasurementStation.records)

MeasurementStation.records = [70]
print("Po zmianie klasy:", first.records, second.records, private.records)

del first.records
print("Po usunięciu przesłonięcia:", first.records, second.records)
