def check_size(path, size):
    if type(size) is not int or size < 0:
        raise ValueError("niepoprawny rozmiar")
    if path.stat().st_size != size:
        raise ValueError("rozmiar pliku jest inny")
