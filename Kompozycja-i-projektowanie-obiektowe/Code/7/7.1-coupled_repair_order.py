class Contact:
    def __init__(self, email):
        self.email = email


class Customer:
    def __init__(self, contact):
        self.contact = contact


class RepairOrder:
    def __init__(self, number, customer):
        self.number = number
        self.customer = customer


def prepare_message(order):
    address = order.customer.contact.email
    return address, f"Zlecenie {order.number}: gotowe"
