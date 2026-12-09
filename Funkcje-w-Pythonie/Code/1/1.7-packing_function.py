def pack_test_stock():
    """Sprawdź pakowanie dla ustalonego zapasu."""
    batch_cost = 3
    stock = 6
    packed = 0

    for attempt in range(3):
        if stock < batch_cost:
            break
        stock -= batch_cost
        packed += 1

    assert packed == 2
    assert stock == 0
    print(f"Partie: {packed}, zapas: {stock}")


print("Pierwsza próba")
pack_test_stock()
print("Druga próba")
pack_test_stock()
print("Koniec prób")
