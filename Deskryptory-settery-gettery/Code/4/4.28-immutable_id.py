from weakref import WeakKeyDictionary


class ImmutableID:
    def __init__(self):
        self.data = WeakKeyDictionary()

    def __get__(self, instance, owner):
        if instance is None:
            return self
        try:
            return self.data[instance]
        except KeyError:
            raise AttributeError("user_id") from None

    def __set__(self, instance, value):
        if instance in self.data:
            raise AttributeError("Cannot modify user ID!")
        self.data[instance] = value

    def __delete__(self, instance):
        raise AttributeError("Cannot delete user ID!")


class Account:
    user_id = ImmutableID()

    def __init__(self, user_id, username):
        self.user_id = user_id
        self.username = username


# Testowanie:
acc = Account(101, "Arthur")
print(acc.user_id)  # 101
