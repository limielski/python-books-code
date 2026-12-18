import sys

for _ in range(2):
    try:
        import wadliwy
    except RuntimeError as error:
        print(error)
    print("wadliwy" in sys.modules, "pomoc" in sys.modules)
