# Kod przykładów — tom 16 „Protokoły w Pythonie”

Katalogi 1–15 zawierają 120 numerowanych plików Python.
Numery odpowiadają rzeczywistej kolejności rozdziałów i listingów,
nie historycznym nazwom plików TeX. 102 programy przeznaczono
do automatycznego generowania wyniku. Pozostałe są definicjami,
próbami zależnymi od innych fragmentów, celowymi błędami lub
przykładami z wynikiem zależnym od środowiska. Zachowano osobno
numerowane wyniki. Atlas (dodatek A) zawiera przykłady inline.

Uruchamiaj konkurencyjne wersje klas osobno. Składaj zależne
fragmenty zgodnie z tekstem:
- R01: 1.3 i 1.5 wymagają registry z 1.2; 1.6 jest fragmentem metody.
  1.1 świadomie kończy się TypeError; 1.9 wypisuje adres obiektu.
- R02: 2.3 wymaga klasy Device z 2.2; 2.1 może pokazywać zmienny adres.
- R03: 3.3 wymaga registry z 3.2. Iterator z 3.5 nie ma końca,
  ale przykład pobiera tylko trzy elementy; nie materializuj go.
  3.6 i 3.7 to osobne definicje.
- R04: 4.1 korzysta z klasy Batch z wcześniejszej części.
  4.3–4.6 to dwa przykłady z osobno numerowanymi wynikami.
- R05: uruchamiaj próby plikowe wyłącznie w nowym katalogu
  ćwiczeń. 5.1 pokazuje kontrolowaną awarię i zamknięcie pliku. 5.2 tworzy dziennik.txt, 5.6 definiuje zmianę cwd,
  5.7 zapisuje scalony plik. 5.8 mierzy rzeczywisty czas.
- R08: nie utrwalaj losowanych wartości hash; 8.6 ma osobno
  numerowany wynik.
- R12: 12.5 wypisuje ścieżkę zależną od platformy.
- R13: przykłady asyncio są skończonymi symulacjami lokalnymi.
- R14: 14.24 pozostawiono jako ćwiczenie z przewidywaniem błędu.
  14.23 tworzy własny katalog tymczasowy.

## Próby wersji

Przykłady plikowe działają na Pythonie 3.13–3.15. Rozdział 15 zawiera
osobny listing dla `io.Reader` i `io.Writer` od 3.14. Listing kluczy
konfiguracji wykorzystuje `frozendict` w 3.15, a w 3.13–3.14 krotkę
posortowanych par. Próby V01–V08 sprawdzają różnice opisane w tekście.
Warianty Pythona 3.16 służą wyłącznie do zapowiedzi i mają ścieżkę
zgodną z wcześniejszymi wersjami.
