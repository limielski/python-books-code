# Kod przykładów — tom 12 „Generatory i leniwe przetwarzanie danych”

Katalogi `1/`–`9/` zawierają 51 numerowanych plików Pythona.
Nazwa `<rozdział>.<listing>-<nazwa>.py` wskazuje numer listingu;
luki odpowiadają fragmentom umieszczonym w tekście. Szesnaście samodzielnych,
skończonych przykładów ma automatycznie generowany wynik.
Zachowano osobno podpisane, numerowane wyniki oraz próby wymagające
wcześniejszych definicji. Pomiar timeit (4.12) pozostaje bez
automatycznego wyniku: jego czas zależy od środowiska.

## Praca z kodem wykładowym

Główną wersją kursu jest Python 3.15. W wersjach 3.13 i 3.14
zastosuj wartownika z 1.13 oraz pętlę z 6.14. Plik 6.15 wymaga
co najmniej Pythona 3.15. W Pythonie 3.13 użyj 5.15 zamiast 5.14.
Dla 7.11 porównaj ślad z 7.12 na Pythonie 3.15 lub z 7.13 na 3.13
i 3.14. Przykład 8.17 to zapowiedź Pythona 3.16. W wersjach
3.13–3.15 korzystaj z 8.16.

Pracuj na kopiach, w osobnym katalogu ćwiczeń. Składaj przykłady
z kolejnych definicji i fragmentów inline zgodnie z tekstem.
Konkurencyjne wersje funkcji zastępuj, zamiast łączyć wszystkie
warianty. Przed wykonaniem przewidź wartości, liczbę wywołań
i kolejność operacji. Nie materializuj nieskończonych strumieni.

| Rozdział | Przygotowanie przykładu |
| --- | --- |
| 1 | Zachowaj definicję convert i dane z 1.1 dla prób 1.3, 1.6, 1.8 i 1.9. Do 1.9 oraz 1.10 zachowaj także `from itertools import islice` z 1.8. 1.4 i 1.5 są niezależne. |
| 2 | Porównaj 2.1–2.3. Zachowaj demo z 2.4 dla próby 2.6, a squares z 2.3 dla 2.8. |
| 3 | Porównaj 3.1–3.3. Do prób 3.4, 3.6 i 3.7 użyj generatora numbered z 3.3. |
| 4 | Porównaj 4.1 i 4.2; funkcję get_readings z 4.2 wykorzystaj w zależnych próbach. 4.9, 4.10 i 4.12 stanowią osobne warianty. |
| 5 | Użyj definicji etapów z 5.4 dla prób 5.5, 5.9 i 5.11. Dla 5.8 potrzebne są dane values z 5.7. W 5.17 zachowaj jeden strumień do obu pobrań. |
| 6 | Użyj źródeł z 6.3 dla 6.4 i 6.6; dla 6.10 zachowaj child z 6.8. Przykład 6.12 jest odrębnym doświadczeniem o close. |
| 7 | Przygotuj plik pomiary.txt zgodnie z instrukcją poniżej; dla 7.7–7.9 zachowaj definicję iter_lines z 7.6. |
| 8 | Użyj generatora numbers z 8.3 dla 8.5 i 8.8. Porównuj 8.10 i 8.12 osobno; 8.14 bada efekty przed yield. |
| 9 | Porównaj 9.1 i 9.3. Użyj definicji Reading i selected z 9.5 dla próby 9.6. Kod 9.10 dopisz na końcu kopii 9.9. |

### Dane do rozdziału 7

W osobnym katalogu ćwiczeń zapisz poniższe cztery linie jako
`pomiary.txt` w UTF-8 (listing 7.1), obok kopii plików Python:

```text
INFO: początek
WARN: temperatura
INFO: odczyt
WARN: napięcie
```

Uruchamiaj przykłady z tego katalogu, np.
`python3 7.2-read_all_lines.py` lub `python3 7.4-first_warning.py`.
Wyniki zależą od danych wejściowych; nie wymagamy istnienia
prywatnego pliku autora podczas kompilacji książki.

## Doświadczenia E01–E18

Każdy z dziewięciu modułów z tabeli zawiera komplet definicji do
podanych w rozdziale prób. Użyj świeżego przebiegu dla każdej próby
z wyjątkiem doświadczeń ze współdzieleniem iteratora. Testy tworzą
dane w pamięci lub w katalogu tymczasowym. Zestaw obejmuje 61 testów.
Z katalogu tomu, w którym widać podkatalog `Code`, wykonaj

```bash
python3 -m unittest discover -s Code/tests -v
```

Po rozpakowaniu archiwum z samym kodem przejdź do katalogu `files`.
Jeżeli widzisz w nim katalogi `1`–`9` oraz `tests`, użyj krótszej ścieżki.

```bash
python3 -m unittest discover -s tests -v
```

| Rozdział | Listing do doświadczeń |
| --- | --- |
| 1 | 1/1.11-leniwe_formatowanie.py |
| 2 | 2/2.10-slad_odczytu.py |
| 3 | 3/3.8-numeracja_odczytow.py |
| 4 | 4/4.13-raport_z_odczytow.py |
| 5 | 5/5.16-potok_ostrzezen.py |
| 6 | 6/6.17-delegowanie_rejestrow.py |
| 7 | 7/7.15-plik_ostrzezen.py |
| 8 | 8/8.18-bledy_potoku.py |
| 9 | 9/9.9-przeglad_rejestrow.py |
