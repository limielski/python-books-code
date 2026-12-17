# Listingi i doświadczenia tomu 4

Każdy podkatalog odpowiada numerowi rozdziału. Numery w nazwach plików są zgodne z numeracją listingów. Część poleceń powłoki znajduje się bezpośrednio w tekście.

Uruchamiaj samodzielne przykłady z katalogu tomu, na przykład `python3 Code/9/9.7-continue_after_restart.py`. Przykład `Code/1/1.7-command_traceback.py` celowo kończy się nieobsłużonym `ValueError`. Pozostałe pliki mają normalnie zakończyć działanie, także jeśli pokazują przechwycony wyjątek. Przykłady wersji korzystają z wariantów dla Pythonów 3.13, 3.14 i 3.15. Na wynik wpływają wersja interpretera i, w doświadczeniach oznaczonych jako POSIX, system plików.

- Rozdział 1, E01–E02. Konwersja numeru, granica zakresu i celowy, nieobsłużony wyjątek w 1.7.
- Rozdział 2, E03–E04. Wąski zakres obsługi, dziennik prób, PEP 758 i PEP 765.
- Rozdział 3, E05–E06. Walidacja transferu, łańcuch przyczyn i obsługa części grupy wyjątków.
- Rozdział 4, E07–E08. Kodowanie UTF-8, tryby zapisu i pozycja odczytu.
- Rozdział 5, E09–E10. Zamykanie po częściowym zapisie, walidacja przed otwarciem, strumienie w pamięci, dekoratory kontekstu.
- Rozdział 6, E11–E12. Format JSON z wersją, walidacja identyfikatorów, rozszerzenia dekodera.
- Rozdział 7, E13–E14. Rozróżnienie niepowodzeń odczytu, zachowanie stanu i znacznik braku.
- Rozdział 8, E15–E16. Kopia bajtowa, zapis kandydata i próby po obu stronach zastąpienia.
- Rozdział 9, E17–E18. Wznowienie w oddzielnym procesie i polecenia rozdzielające stan na dysku od stanu w pamięci.
- Rozdział 10, E19–E22. Daty, obliczenia kalendarzowe i terminy w pliku JSON Lines.
- Rozdział 11, E23–E26. UTC, strefy i rejestr zdarzeń. Przykłady korzystają z bazy IANA. Jeśli jej brakuje, zainstaluj pakiet tzdata w środowisku Pythona.
- Rozdział 12, E27–E32. SQLite, transakcje i trwałość pomiarów. Listingi 12.39 i 12.40 pokazują zapis i odczyt chwil UTC.

Programy 10.6, 11.13 i 11.17 pokazują wyniki zależne od chwili uruchomienia lub szybkości komputera.

Dodatkowe próby porównują diagnozę wyjątku (3.10), zamknięcie iteratora przed końcem odczytu (5.15) oraz bieżącą kontrolę ścieżki z wynikiem z pamięci (7.11). Wynik Path.info zależy od wersji interpretera. W 3.13 listing 7.11 pokazuje kontrolę bezpośrednią przed zmianą i po niej.

## Projekt SQLite z rozdziału 12

W podkatalogu `Code/12/` znajdziesz pięć plików projektu. Skopiuj je do nowego, pustego katalogu `ewidencja-sqlite`. W kopiach pomiń numer listingu i pierwszy łącznik. Pliki źródłowe zachowaj pod dotychczasowymi nazwami.

| Plik z katalogu `Code/12/` | Nazwa w katalogu projektu |
| --- | --- |
| `12.30-schema.sql` | `schema.sql` |
| `12.31-measurements.py` | `measurements.py` |
| `12.33-batch.csv` | `batch.csv` |
| `12.34-rejected-batch.csv` | `rejected-batch.csv` |
| `12.36-check_measurements.py` | `check_measurements.py` |

Otwórz terminal w katalogu projektu. Polecenie `python3 check_measurements.py` wykonuje próby w osobnym katalogu tymczasowym. Aby przygotować własną bazę do ćwiczeń w sekcji 12.7, wykonaj poniższą sekwencję od początku tylko raz w katalogu bez pliku `measurements.db`.

```sh
python3 measurements.py init
python3 measurements.py seed
python3 measurements.py add A 3 740
python3 measurements.py import batch.csv
python3 measurements.py list B --limit 10
```

Powinny pojawić się dwa odczyty B, najpierw numer 2 (702 mV), potem numer 1 (698 mV). Jeśli baza zawiera już te odczyty, przejdź do ćwiczeń. Ponowne dodanie tych samych numerów naruszy warunek unikatowości. Do powtórki użyj nowego katalogu.
