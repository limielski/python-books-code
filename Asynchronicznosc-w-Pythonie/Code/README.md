# Tom 14 — listingi i doświadczenia

Każdy z 51 listingów ma osobny plik. Katalogi `1/`–`9/` odpowiadają rozdziałom. Pliki z przyrostkiem
`_315.py` wykonuj od Pythona 3.15. Rozdziały 7 i 8 podają działające
odpowiedniki dla 3.13 i 3.14. Przykład `aiter` używa wariantu wspólnego
na stabilnych wydaniach i ma dodatkową gałąź przedpremierową 3.16.

Z katalogu tomu uruchom testy biblioteki standardowej.

```bash
python3 -m unittest discover -s Code/tests -v
```

Po rozpakowaniu samodzielnego ZIP-a przejdź do katalogu zawierającego
katalogi `1/`–`9/` i `tests/`. Tę samą postać polecenia zastosuj wewnątrz `Code/`.

```bash
python3 -m unittest discover -s tests -v
```

Uruchom programy bez opcji `-O`, aby zachować sprawdzenia `assert`.
Listingi 2.5, 3.6, 4.7, 5.5, 6.5 i 8.7 przy poprawnym przebiegu kończą się
bez wydruku. W 9.5 wszystkie trzy odczyty i kontrola wyników działają też z `-O`.

| Doświadczenia | Plik |
| --- | --- |
| E01–E02 | `1/1.3-dwa_odczyty.py` |
| E03–E04 | `2/2.4-kontrolowane_zawieszenie.py` |
| E05–E06 | `3/3.5-granica_petli.py` |
| E07–E08 | `4/4.6-kolejnosc_i_licznik.py` |
| E09–E10 | `5/5.4-budzet_czasu.py` |
| E11–E12 | `6/6.4-wlasnosc_anulowania.py` |
| E13–E14 | `7/7.8-kolejka_z_limitem.py` |
| E15–E16 | `8/8.6-zakres_polaczenia.py` |
| E17–E18 | `9/9.4-sesja_pomiarowa.py` |

Dodatkowy przykład w `9/9.5-odczyt_lokalny.py` otwiera port przypisany
przez system na adresie 127.0.0.1. Wyniki przykładu z pomiarem czasu
oraz doświadczenia z lokalnym portem uzyskuj bezpośrednio przy uruchomieniu.
