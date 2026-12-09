def warning_lines(lines):
    for line in lines:
        if line.startswith("WARN:"):
            yield line.removesuffix("\n")

with open("pomiary.txt", encoding="utf-8") as file:
    warnings = warning_lines(file)
    print(next(warnings, None))
