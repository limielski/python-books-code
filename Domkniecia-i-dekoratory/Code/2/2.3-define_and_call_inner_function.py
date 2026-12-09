def outer():
    print("Wchodzę do outer")

    def inner():
        print("Wykonuję inner")

    print("Po definicji inner")
    inner()


outer()
