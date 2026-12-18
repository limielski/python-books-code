def printed_pages(pages: int, jobs: int) -> int:
    return pages * jobs

raw = "12"
pages = int(raw)
print(printed_pages(pages, 3))
