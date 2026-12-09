import warnings

# Celowo wadliwy kod w kontrolowanym napisie.
source = """def bad():
    try:
        int("brak")
    finally:
        return 0
"""
with warnings.catch_warnings(record=True) as seen:
    warnings.simplefilter("always", SyntaxWarning)
    try:
        program = compile(source, "<proba>", "exec")
    except SyntaxError:
        program = None

if program is None:
    print("SyntaxError")
else:
    print("SyntaxWarning:", any(
        item.category is SyntaxWarning for item in seen
    ))
    namespace = {}
    exec(program, namespace)
    print("Wynik wadliwy:", namespace["bad"]())


def good():
    try:
        return int("brak")
    finally:
        print("Sprzatanie")


try:
    good()
except ValueError:
    print("ValueError pozostaje widoczny")
