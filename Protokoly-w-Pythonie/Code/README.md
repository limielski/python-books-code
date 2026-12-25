# Kod przykładów — tom 16 „Protokoły w Pythonie”

Katalogi 1–15 zawierają 129 numerowanych plików Pythona.
Numery odpowiadają rzeczywistej kolejności rozdziałów i listingów,
nie historycznym nazwom plików TeX. 113 programów przeznaczono
do automatycznego generowania wyniku. Pozostałe są definicjami,
próbami zależnymi od innych fragmentów, celowymi błędami lub
przykładami z wynikiem zależnym od środowiska. Zachowano osobno
numerowane wyniki. Oba przykłady z dodatku A dostępne są również
w plikach katalogu `A/`. Łącznie otrzymujesz 131 programów i fragmentów
w plikach oraz osobny zestaw testów.

Uruchamiaj konkurencyjne wersje klas osobno. Składaj zależne
fragmenty zgodnie z tekstem:
- R01: 1.3 i 1.5 wymagają registry z 1.2; 1.6 jest fragmentem metody.
  1.1 świadomie kończy się TypeError; 1.9 wypisuje adres obiektu.
- R02: 2.3 wymaga klasy Device z 2.2; 2.1 może pokazywać zmienny adres.
- R03: 3.3 wymaga registry z 3.2. Iterator z 3.5 nie ma końca,
  ale przykład pobiera tylko trzy elementy; nie materializuj go.
  3.6 i 3.7 to osobne definicje.
- R04: 4.1 korzysta z klasy Batch z listingu 3.2, w której
  można iterować, a nie ma jeszcze metody `__len__`.
  4.3–4.6 to dwa przykłady z osobno numerowanymi wynikami.
- R05: uruchamiaj próby plikowe wyłącznie w nowym katalogu
  ćwiczeń. 5.1 pokazuje kontrolowaną awarię i zamknięcie pliku.
  5.2 dopisuje wiersz do pliku `dziennik.txt`. W 5.6 znajdziesz menedżer
  zmiany katalogu. Program 5.7 tworzy dwa pliki i wywołuje `merge_logs`
  w osobnym katalogu tymczasowym. Przy własnym wywołaniu podaj niepustą
  listę wejść UTF-8 i odrębny cel. Po udanym scaleniu funkcja zastąpi
  jego poprzednią treść. Program 5.8 mierzy rzeczywisty czas.
- R08: nie utrwalaj losowanych wartości hash; 8.6 ma osobno
  numerowany wynik.
- R12: 12.5 wypisuje ścieżkę zależną od platformy.
- R13: przykłady asyncio są skończonymi symulacjami lokalnymi.
- R14: 14.24 pozostawiono jako ćwiczenie z przewidywaniem błędu.
  14.23 tworzy własny katalog tymczasowy. W 14.26 przekazuj do każdej
  próby pusty magazyn, a dla JSON również nową ścieżkę.
- R15. Pełny program D01 uruchom poleceniem
  `python3 15/15.1-storage_decision.py` z katalogu `Code`.
  Programy 15.2 i 15.3 wykonują jeden odczyt do ośmiu znaków.

## Próby wersji

Wersją główną jest Python 3.15. W Pythonie 3.13 użyj 15.2 zamiast 15.3,
który korzysta z `io.Reader` i `io.Writer` dostępnych od wersji 3.14. Listing kluczy
konfiguracji wykorzystuje `frozendict` w 3.15, a w 3.13–3.14 krotkę
posortowanych par. Próby V01–V08 sprawdzają różnice opisane w tekście.
Warianty Pythona 3.16 służą wyłącznie do zapowiedzi i mają ścieżkę
zgodną z wcześniejszymi wersjami.

| Próba | Listing | Próba | Listing |
| --- | --- | --- | --- |
| V01 | 3.9 | V05 | 12.7 |
| V02 | 5.9 | V06 | A.1 |
| V03 | 7.7 | V07 | 2.10 |
| V04 | 9.6 | V08 | 13.7 |

## Testy

W katalogu `Code` wykonaj oba polecenia. Testy korzystają z biblioteki
standardowej, a próby zapisu z osobnych katalogów tymczasowych.

```sh
python3 -W error -m unittest discover -s tests -v
python3 -O -W error -m unittest discover -s tests -v
```

W drugim przebiegu Python pomija instrukcje `assert`. Testy sprawdzają
także rzeczywiste zmiany stanu, w tym zawartość pliku i kanału oraz
liczniki wywołań. W Pythonie 3.13 próba 15.3 zostanie pominięta.
