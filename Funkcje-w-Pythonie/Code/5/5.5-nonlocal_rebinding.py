counter = 100


def experiment():
    counter = 0

    def count_trial():
        nonlocal counter
        counter += 1

    count_trial()
    count_trial()
    return counter


print(experiment())
print(experiment())
print(counter)
