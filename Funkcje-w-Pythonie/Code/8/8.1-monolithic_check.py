reading = 8
threshold = 10
difference = reading - threshold
shortage = max(0, -difference)
cost = 3 * shortage
print(cost)
