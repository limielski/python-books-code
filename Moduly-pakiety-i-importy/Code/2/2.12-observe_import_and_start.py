from contextlib import redirect_stdout
from io import StringIO


if not __debug__:
    raise SystemExit("Uruchom bez -O i -OO")

observed = StringIO()
with redirect_stdout(observed):
    import start_stanowisk
assert observed.getvalue() == ""
print("Import bez wydruku:", observed.getvalue() == "")

group = start_stanowisk.main()
fresh = start_stanowisk.main()
print("Niezależne:", group.members()[0] is not fresh.members()[0])
