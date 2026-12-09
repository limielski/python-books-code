for reading in range(1, 7):
    if reading >= 4:
        reaction = "Pomiar przyjęty."
    else:
        reaction = "Odczyt poniżej progu."
    print(f"{reading}: {reaction}")
