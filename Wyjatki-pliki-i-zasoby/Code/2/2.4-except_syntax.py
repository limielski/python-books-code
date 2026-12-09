# Kontrolowane fragmenty zrodlowe, nie dane od uzytkownika.
parenthesized = """try:
    int("brak")
except (ValueError, TypeError):
    print("Obsluga")
"""
unparenthesized = parenthesized.replace(
    "(ValueError, TypeError)", "ValueError, TypeError"
)
with_as = unparenthesized.replace(
    "TypeError:", "TypeError as error:"
)

for name, source in (
    ("nawiasy", parenthesized),
    ("bez nawiasow", unparenthesized),
    ("bez nawiasow z as", with_as),
):
    try:
        compile(source, "<proba>", "exec")
    except SyntaxError:
        print(name, "SyntaxError")
    else:
        print(name, "OK")
