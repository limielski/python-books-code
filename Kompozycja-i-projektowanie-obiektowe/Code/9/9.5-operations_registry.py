class Operations:
    def __init__(self):
        self._rules = {}

    def register(self, name, rule):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("invalid name")
        if name in self._rules:
            raise ValueError("duplicate name")
        if not callable(rule):
            raise TypeError("rule must be callable")
        self._rules[name] = rule

    def perform(self, name, workshop):
        if name not in self._rules:
            raise ValueError("unknown operation")
        self._rules[name](workshop)
