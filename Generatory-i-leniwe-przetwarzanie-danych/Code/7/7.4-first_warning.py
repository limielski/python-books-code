with open("pomiary.txt", encoding="utf-8") as file:
    for line in file:
        if line.startswith("WARN:"):
            print(line.removesuffix("\n"))
            break
