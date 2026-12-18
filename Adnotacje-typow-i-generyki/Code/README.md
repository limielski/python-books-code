# Kod przykładów — tom 11 „Adnotacje typów i generyki”

Katalogi `1/`–`9/` zawierają 73 numerowane pliki wykładowe.
Nazwa `<rozdział>.<listing>-<nazwa>.py` wskazuje numer listingu;
luki odpowiadają fragmentom inline. Osiem samodzielnych programów
ma wynik generowany przez LBT. Pozostałe pliki zawierają definicje,
próby z asercjami lub kod do analizy statycznej, w tym świadomie
niezgodny z adnotacjami. Nie poprawiamy takich niezgodności tylko
po to, by analizator przestał zgłaszać diagnostykę.

## Praca z kodem wykładowym

Pracuj na kopiach, w osobnym katalogu ćwiczeń. Składaj przykłady
z kolejnych definicji i fragmentów inline według tekstu; zastępuj
konkurencyjne wersje funkcji lub klas. Nie uruchamiaj automatycznie
całego katalogu jako jednego programu. Przykłady wykorzystujące
składnię PEP 695 wymagają Pythona co najmniej 3.12; zalecana baza
zgodności serii to Python 3.13.

| Rozdział | Przygotowanie przykładu |
| --- | --- |
| 1 | Porównaj 1.1–1.3. W 1.6 wywołaj `example()`, aby zobaczyć zamierzony błąd. W 1.7 porównaj wydruk i wartość `None`. Zapisz 1.9 i 1.10 razem w `test_pages.py`. |
| 2 | Do `test_prices.py` weź z 2.1 sam słownik `prices`. Dodaj 2.2, 2.9 i 2.10. Uruchom `python3 -m pytest -q test_pages.py test_prices.py`. Powinny przejść cztery testy. Celowy błąd z 2.5 sprawdzaj osobno. |
| 3 | Uruchamiaj poszczególne warianty osobno; 3.3 i 3.11 celowo naruszają kontrakt statyczny. |
| 4 | Z 4.1 zachowaj obie reguły ceny. Weź import i definicję `quote` z 4.2. Do powiadomienia użyj 4.5 i 4.6. Próby z niezgodną sygnaturą sprawdź osobno. |
| 5 | W definicjach 5.2–5.4 zachowaj wspólne importy `Sequence` i `Any`. Dla 5.5–5.11 zacznij od 5.5 i pozostaw definicję `T`. Na pierwszym poziomie ćwiczeń w rozdziale 5 nazwij własną funkcję `latest_entry` i porównaj ją z `require_last` z listingu 5.17. |
| 6 | Porównaj 6.2–6.3 z 6.4 i 6.12; do właściwej wersji dodaj próby z tekstu. |
| 7 | Zapisz 7.2 jako `druk.py`. Uruchom `python3 -m mypy --strict druk.py` i porównaj z 7.3. Do nowego pliku wklej 7.4 i 7.5. Zachowaj `find_price`. Uruchom analizę i wywołaj `example()` oraz `describe("ulotka")`. |
| 8 | 8.1 i 8.2 to kolejne warianty. Do 8.3 dopisz 8.4–8.5. Naruszenia z 8.6 zbadaj osobno. W nowym pliku zachowaj `from typing import TypedDict` i dodaj 8.8–8.13. W 8.13 policz pola `a`. 8.14 to osobny program. |
| 9 | Porównaj 9.1 i 9.2; pozostałe definicje oraz zależne fragmenty badaj w kolejności tekstu. |

W R07 analiza statyczna i wykonanie Pythona stanowią odrębne
doświadczenia. Treść diagnostyki zależy od wersji narzędzia, konfiguracji i numerów linii.
Próby wykonania i analizę odczytuj oddzielnie.
W R07 7.1 i R09 9.1 pozostawiono listing bez automatycznego wyniku,
aby zachować polecenie przewidywania wyniku po listingu.

## Doświadczenia E01–E18

Z katalogu `Adnotacje-typow-i-generyki/Code` przygotuj katalog prób.
W wybranym środowisku potrzebne są pytest 9.2.0 i mypy 2.4.1.

```bash
python3 -m pip install pytest==9.2.0 mypy==2.4.1
work=$(mktemp -d)
cp 1/1.14-measurement_contract.py "$work/measurement_contract.py"
cp 1/1.15-test_measurement_contract.py "$work/test_measurement_contract.py"
cp 2/2.15-sample_lookup.py "$work/sample_lookup.py"
cp 2/2.16-test_sample_lookup.py "$work/test_sample_lookup.py"
cp 3/3.16-sample_index.py "$work/sample_index.py"
cp 3/3.17-test_sample_index.py "$work/test_sample_index.py"
cp 4/4.10-measurement_callbacks.py "$work/measurement_callbacks.py"
cp 4/4.11-test_measurement_callbacks.py "$work/test_measurement_callbacks.py"
cp 5/5.17-generic_selection.py "$work/generic_selection.py"
cp 5/5.18-test_generic_selection.py "$work/test_generic_selection.py"
cp 6/6.14-reading_journal.py "$work/reading_journal.py"
cp 6/6.15-test_reading_journal.py "$work/test_reading_journal.py"
cp 7/7.9-types_ok.py "$work/types_ok.py"
cp 7/7.10-types_bad.py "$work/types_bad.py"
cp 7/7.11-check_static.py "$work/check_static.py"
cp 8/8.18-sample_records.py "$work/sample_records.py"
cp 8/8.19-test_sample_records.py "$work/test_sample_records.py"
cp 9/9.11-validated_pipeline.py "$work/validated_pipeline.py"
cp 9/9.12-test_validated_pipeline.py "$work/test_validated_pipeline.py"
(cd "$work" && python3 -m pytest -q)
(cd "$work" && python3 check_static.py)
(cd "$work" && python3 measurement_contract.py)
```

Plik types_bad.py zawiera zamierzone naruszenia. Skrypt check_static.py
porównuje ich kody, pozycje i krotność z komentarzami expect. Polecenia
zależne od wersji są oznaczone w rozdziałach i wykonywane osobno.


### Jak sprawdzić wynik

W katalogu prób jest 19 modułów. Przy braku błędów pytest zalicza 38 testów.
Pierwsze dwa dotyczą miernika z 1.14. Jego osobne uruchomienie pokazuje adnotacje i sprawdza,
czy odrzucona poprawka zachowuje poprzednią wartość. Cztery testy z wykładu w rozdziałach 1 i 2
uruchamiaj w osobnym katalogu.

Skrypt `check_static.py` wymaga mypy w tym samym środowisku co użyty interpreter.
W E13 analizuje `types_ok.py`, `sample_index.py`, `sample_records.py` oraz `validated_pipeline.py`.
W E14 oczekuje w `types_bad.py` sześciu diagnostyk, w tym dwóch w jednym wierszu.
O wyniku decydują nazwa pliku, numer wiersza, kod i liczba powtórzeń.
Zachowaj wersje zwracane przez `python3 --version` i `python3 -m mypy --version`.

Do uruchomienia samego projektu końcowego wystarczy sześć modułów z 2.15, 5.17,
6.14, 8.18, 9.11 i 9.12 po nadaniu nazw z powyższych poleceń.
Polecenie `python3 -m pytest -q test_validated_pipeline.py` uruchamia osiem testów
z pełnego zestawu. Wykonuj te próby bez opcji `-O`, aby zachować również asercje
w zwykłych skryptach Pythona.
