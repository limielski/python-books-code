from types import get_original_bases, new_class, prepare_class, resolve_bases


class Schema:
    pass


class Provider:
    def __mro_entries__(self, original_bases):
        assert original_bases == (self,)
        return (Schema,)


provider = Provider()
bases = resolve_bases((provider,))
assert bases == (Schema,)
winner, ns, remaining = prepare_class("Report", bases)
assert winner is type and ns == {} and remaining == {}

try:
    type("Report", (provider,), {})
except TypeError:
    print("Samo type nie rozwiązuje zamienników baz")
else:
    raise AssertionError("Oczekiwano TypeError")


def body(namespace):
    namespace["__module__"] = __name__
    namespace["format_name"] = "text"


Report = new_class("Report", (provider,), exec_body=body)
assert Report.__bases__ == (Schema,)
original = get_original_bases(Report)
assert original == (provider,)
assert Report.format_name == "text"
print(Report.__name__, Report.__bases__[0].__name__)
