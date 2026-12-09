def spend(energy):
    print(f"Przed: {energy}")
    energy = energy - 3
    print(f"Po: {energy}")


reserve = 6
spend(reserve)
print(f"Rezerwa: {reserve}")
