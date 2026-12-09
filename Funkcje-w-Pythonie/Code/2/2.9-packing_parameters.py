def report_packing(signal, stock):
    packed = 0
    if signal >= 4:
        for attempt in range(3):
            if stock < 3:
                break
            stock -= 3
            packed += 1
    print(f"Sygnał {signal}: partie {packed}, zapas {stock}.")


report_packing(3, 6)
report_packing(4, 6)
report_packing(4, 4)
