first_reading = 1.231
second_reading = 1.234
threshold = 1.233

first_display = f"{first_reading:.2f}"
second_display = f"{second_reading:.2f}"

print(f"Pierwszy odczyt: {first_display}.")
print(f"Drugi odczyt: {second_display}.")
print("Identyczny zapis:", first_display == second_display)
print("Równe odczyty:", first_reading == second_reading)
print("Pierwszy przyjęty:", first_reading >= threshold)
print("Drugi przyjęty:", second_reading >= threshold)
