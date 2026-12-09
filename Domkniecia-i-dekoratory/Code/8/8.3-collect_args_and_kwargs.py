def show_arguments(*args, **kwargs):
    print("Pozycyjne:", args)
    print("Nazwane:", kwargs)

show_arguments("ANTENA", 2, verbose=True)
