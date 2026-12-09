for number in (-1, 256):
    try:
        bytes([number])
    except ValueError:
        print(number, "poza zakresem")
