# Kod przykładów z tomu XV „Deskryptory, settery, gettery”

Numer w nazwie pliku odpowiada numerowi listingu w książce.
W archiwum znajdziesz 83 pliki przykładów, w tym V01–V06, i moduł testów.
Pozostałe 17 listingów to fragmenty w tekście. Samodzielne programy
uruchamiaj w osobnych procesach. Przykłady zależne składaj na kopii,
przenosząc najpierw potrzebne definicje bez scenariuszy testowych.

## Kolejność pracy

- W rozdziałach 1 i 2 przykłady metod i właściwości możesz uruchamiać oddzielnie.
- W rozdziale 3 połącz 3.2 z 3.3. Listing 3.6 to odrębny wariant.
  Do próby 3.7 użyj klas z 3.8. Sprawdź osobno głośność 11 i jasność 0,
  bo pierwszy nieobsłużony wyjątek zatrzymuje program.
- Do prób 4.7–4.11 użyj klasy Panel z 4.6. Przed 4.8 i przed 4.9 odtwórz
  oba obiekty z 4.7. W 4.11 przed każdym wywołaniem utwórz nowy Panel(50).
- Do 4.15–4.16 wstaw klasę NonNegative z 3.6. Do 4.22 i 4.24 użyj 4.21.
  Próby 4.18 i 4.27 wymagają odpowiednio rozwiązań 4.19 i 4.28.
  W 4.29 potrzebujesz NonNegative z 3.6 oraz NumberRange z 3.8.
  Do 4.34 i 4.36 dołącz TypedField z 4.33. W próbie 4.35 użyj 4.36.
- Do 5.1 skopiuj NonNegative z 3.6. W 5.5 badaj vars(data) wewnątrz main().
- Studium D01 z rozdziału 6 jest samodzielnym programem.
- W rozdziale 7 znajdziesz trzy projekty w 7.4–7.6 i kontrpróbę 7.8.
  W 7.7 próba V06 sprawdza zachowanie właściwe dla uruchomionej wersji
  CPythona. W 3.13–3.15 oczekuje odmowy utworzenia słabej referencji do ramki.

## Testy

Z katalogu tomu w repozytorium wykonaj

    python3 -m unittest discover -s Code/tests -v

Z katalogu rozpakowanego ZIP, obok katalogów rozdziałów, wykonaj

    python3 -m unittest discover -s tests -v

Powtórz wybrany wariant z opcją `-O` po `python3`, aby sprawdzić także
wykonanie z pominięciem instrukcji `assert`.
