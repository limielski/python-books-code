station_count = 3
attempt_limit = 3
total_attempts = 0

for station in range(1, station_count + 1):
    station_attempts = 0
    for attempt in range(1, attempt_limit + 1):
        station_attempts += 1
        if station == 2 and attempt == 2:
            print(f"Stanowisko {station}: usterka w próbie {attempt}.")
            break
    total_attempts += station_attempts
    print(f"Stanowisko {station}: liczba prób: {station_attempts}.")

print(f"Łączna liczba prób: {total_attempts}.")
