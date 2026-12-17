# Kontrolowane fragmenty źródłowe, nie dane od użytkownika.
parenthesized = """try:
    int("brak")
except (ValueError, TypeError):
    print("Obsługa")
"""
unparenthesized = parenthesized.replace(
    "(ValueError, TypeError)", "ValueError, TypeError"
)
with_as = unparenthesized.replace(
    "TypeError:", "TypeError as error:"
)

for name, source in (
    ("nawiasy", parenthesized),
    ("bez nawiasów", unparenthesized),
    ("bez nawiasów z as", with_as),
):
    try:
        compile(source, "<próba>", "exec")
    except SyntaxError:
        print(name, "SyntaxError")
    else:
        print(name, "OK")
