def checked_pages(pages: int, jobs: int) -> int:
    if type(pages) is not int or type(jobs) is not int:
        raise TypeError("Oczekiwano liczb całkowitych")
    if pages < 0 or jobs < 0:
        raise ValueError("Liczby nie mogą być ujemne")
    return pages * jobs
