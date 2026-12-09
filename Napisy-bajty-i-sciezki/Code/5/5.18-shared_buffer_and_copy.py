first = bytearray([10, 20, 30])
alias = first
copy = bytearray(first)

alias[0] = 99
print(list(first))
print(list(copy))
print(alias is first)
print(copy is first)
