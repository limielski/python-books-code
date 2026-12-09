def check_radio(device, retries=1, *, verbose=False):
    return device, retries, verbose

values = ("ANTENA", 2)
options = {"verbose": True}

print(check_radio(*values, **options))
