import sys


def main():
    previous_limit = sys.get_int_max_str_digits()
    try:
        sys.set_int_max_str_digits(640)
        number = 10 ** 1000
        print("Próg:", sys.get_int_max_str_digits())
        print("Różnica:", (number + 1) - number)

        try:
            print(number)
        except ValueError:
            print("Wypisanie dziesiętne: ValueError")

        decimal_text = "1" + "0" * 1000
        try:
            int(decimal_text)
        except ValueError:
            print("Odczyt dziesiętny: ValueError")

        hex_text = format(number, "x")
        restored = int(hex_text, 16)
        print("Czy odzyskano wartość?", restored == number)

        sys.set_int_max_str_digits(2000)
        print("Cyfry po zmianie progu:", len(str(number)))
    finally:
        sys.set_int_max_str_digits(previous_limit)


if __name__ == "__main__":
    main()
