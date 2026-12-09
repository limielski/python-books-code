laboratory = "LAB"
status = "GLOBAL"


def demonstrate_scope():
    def inspect_scope():
        status = "ENCLOSING"

        def local_value():
            status = "LOCAL"
            return status

        def enclosing_value():
            return status

        def global_value():
            return laboratory

        def builtin_value():
            return len((20, 22))

        print("L:", local_value())
        print("E:", enclosing_value())
        print("G:", global_value())
        print("B:", builtin_value())
        print("E ponownie:", enclosing_value())

    inspect_scope()
    print("Poza:", status)


demonstrate_scope()
