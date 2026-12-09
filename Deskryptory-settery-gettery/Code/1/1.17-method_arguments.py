class Panel:
    def instance_kind(self):
        return type(self).__name__

    @classmethod
    def class_kind(cls):
        return cls.__name__

    @staticmethod
    def calculation(a, b):
        return a + b


panel = Panel()
print(panel.instance_kind())  # Panel
print(Panel.class_kind())   # Panel
print(panel.class_kind())     # Panel
print(Panel.calculation(2, 3))  # 5
print(panel.calculation(2, 3))    # 5
