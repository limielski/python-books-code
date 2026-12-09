def report_station(label: str, stock: int):
    if stock >= 3:
        stock -= 3
    print(f"{label}: pozostało {stock}.")


east_stock = 6
west_stock = 6
report_station("Wschód", east_stock)
report_station("Zachód", west_stock)
report_station("Wschód", 4)
print("Dane wejściowe:", east_stock, west_stock)
