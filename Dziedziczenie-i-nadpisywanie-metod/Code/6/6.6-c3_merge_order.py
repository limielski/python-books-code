class A:
    pass


class B:
    pass


class C:
    pass


class D(A, B):
    pass


class E(B, C):
    pass


class F(D, E):
    pass


for cls in (D, E, F):
    print(cls.__name__, [base.__name__ for base in cls.__mro__])
