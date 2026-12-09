# Listing i doświadczenia tomu 4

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

Dodatkowe próby porównują diagnozę wyjątku (3.10), zamknięcie iteratora przed końcem odczytu (5.15) oraz bieżącą kontrolę ścieżki z wynikiem z pamięci (7.12). Wynik Path.info zależy od wersji interpretera. W 3.13 listing 7.12 pokazuje kontrolę bezpośrednią przed zmianą i po niej.
