stock = 100
initial = stock
issued = 15
received = 5
print("Początek:", initial)
stock -= issued
print("Po wydaniu:", stock)
stock += received
print("Po dostawie:", stock)
print("Bilans:", stock - initial)
