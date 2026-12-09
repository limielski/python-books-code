def average_temperature():
    return 20.0


function_object = average_temperature
temperature = average_temperature()

print(function_object is average_temperature)
print(temperature)
print(function_object())
