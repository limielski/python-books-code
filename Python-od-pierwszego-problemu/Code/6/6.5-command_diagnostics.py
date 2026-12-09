raw = " 4\t"
rules_shown = False
clean = raw.strip()

if clean == "":
    message = "Brak polecenia."
elif clean == "4":
    if rules_shown:
        message = "Możesz wejść."
    else:
        message = "Najpierw wyświetl zasady."
else:
    message = "Nieznane polecenie."

print(message)
print(f"Surowy wpis: {repr(raw)}, znaków: {len(raw)}")
print(f"Po oczyszczeniu: {repr(clean)}, znaków: {len(clean)}")
