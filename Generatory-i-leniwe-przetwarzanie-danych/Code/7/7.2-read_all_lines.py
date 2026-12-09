with open("pomiary.txt", encoding="utf-8") as file:
    lines = file.readlines()

warnings = [
    line.removesuffix("\n")
    for line in lines if line.startswith("WARN:")
]
print(warnings[:1])
