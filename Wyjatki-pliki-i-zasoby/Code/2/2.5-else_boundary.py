def report(text, correction):
    try:
        reading = int(text)
    except ValueError:
        return "bad_number", None
    else:
        return "ok", reading + int(correction)


print(report("brak", "3"))
print(report("0", "3"))
try:
    report("12", "brak")
except ValueError:
    print("Wyjatek z else")
