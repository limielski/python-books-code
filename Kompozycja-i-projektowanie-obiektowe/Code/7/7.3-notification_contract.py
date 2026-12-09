class Customer:
    def __init__(self, contact):
        self.contact = contact

    def notification_address(self):
        return self.contact.email


class RepairOrder:
    def __init__(self, number, customer):
        self.number = number
        self.customer = customer

    def notification_address(self):
        return self.customer.notification_address()


def prepare_message(order):
    address = order.notification_address()
    return address, f"Zlecenie {order.number}: gotowe"
