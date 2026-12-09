readings = [10, 20]
alias = readings
print(alias is readings)
del readings
alias.append(30)
print(alias)
