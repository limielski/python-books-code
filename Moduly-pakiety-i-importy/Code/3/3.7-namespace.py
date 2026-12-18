import t7r03_namespace.czujnik

print("Package:", hasattr(t7r03_namespace, "__path__"))
print("Reading:", t7r03_namespace.czujnik.Sensor().read(40))
