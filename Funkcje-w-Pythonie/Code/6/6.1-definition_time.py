def initial():
    print("Tworzenie wartości")
    return 10


def report(value=initial()):
    print(value)


print("Po definicji")
report()
report()
report(20)
