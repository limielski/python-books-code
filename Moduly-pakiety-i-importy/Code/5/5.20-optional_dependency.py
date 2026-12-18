try:
    import dodatek
except ModuleNotFoundError as error:
    if error.name != "dodatek":
        raise
    print("Raport podstawowy")
else:
    dodatek.report()
