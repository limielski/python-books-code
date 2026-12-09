def wrong_arity(pages: int, copies: int) -> int:
    return pages * copies * 20

def wrong_result(pages: int) -> str:
    return str(pages)

assert callable(wrong_arity)
assert callable(wrong_result)
