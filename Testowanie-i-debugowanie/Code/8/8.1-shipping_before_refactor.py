def total_with_shipping(subtotal, express=False):
    if subtotal < 0:
        raise ValueError("Suma nie może być ujemna")

    if express:
        if subtotal >= 100:
            return subtotal + 10
        return subtotal + 20

    if subtotal >= 100:
        return subtotal
    return subtotal + 12
