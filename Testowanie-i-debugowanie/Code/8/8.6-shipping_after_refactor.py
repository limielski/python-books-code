def shipping_fee(subtotal, express):
    if express:
        return 10 if subtotal >= 100 else 20
    return 0 if subtotal >= 100 else 12


def total_with_shipping(subtotal, express=False):
    if subtotal < 0:
        raise ValueError("Suma nie może być ujemna")
    return subtotal + shipping_fee(subtotal, express)
