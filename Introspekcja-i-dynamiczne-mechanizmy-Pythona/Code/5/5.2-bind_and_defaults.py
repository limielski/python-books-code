from inspect import Parameter, signature


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 5.2")


def format_report(code, /, unit="V", *values, precision=1, **metadata):
    return code, unit, values, precision, metadata


shape = signature(format_report)
check(tuple(p.kind for p in shape.parameters.values()) == (
    Parameter.POSITIONAL_ONLY,
    Parameter.POSITIONAL_OR_KEYWORD,
    Parameter.VAR_POSITIONAL,
    Parameter.KEYWORD_ONLY,
    Parameter.VAR_KEYWORD,
))
try:
    shape.bind(precision=2)
except TypeError:
    print("Związanie kompletne wymaga kodu stanowiska")
else:
    raise AssertionError("Brak kodu powinien zostać wykryty")

partial = shape.bind_partial(precision=2)
check(partial.arguments == {"precision": 2})

complete = shape.bind("A", precision=2, operator="OP")
check(complete.arguments == {
    "code": "A", "precision": 2, "metadata": {"operator": "OP"},
})
complete.apply_defaults()
check(complete.arguments["values"] == ())
check(format_report(*complete.args, **complete.kwargs) == (
    "A", "V", (), 2, {"operator": "OP"},
))

collected = shape.bind("B", "mV", 12, 13, code="etykieta")
check(collected.arguments["values"] == (12, 13))
check(collected.arguments["metadata"] == {"code": "etykieta"})
print("Po uzupełnieniu domyślnych:", complete.arguments)
