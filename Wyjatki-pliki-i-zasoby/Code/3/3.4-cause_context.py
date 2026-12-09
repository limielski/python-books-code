def read(text, mode):
    try:
        return int(text)
    except ValueError as error:
        if mode == "explicit":
            raise ValueError("invalid calibration") from error
        if mode == "hidden":
            raise ValueError("invalid calibration") from None
        raise ValueError("invalid calibration")


for mode in ("implicit", "explicit", "hidden"):
    try:
        read("brak", mode)
    except ValueError as error:
        print(mode, str(error))
        print("cause:", type(error.__cause__).__name__)
        print("context:", type(error.__context__).__name__)
        print("suppress:", error.__suppress_context__)
