# Kod przykładów — tom 11 „Adnotacje typów i generyki”

Katalogi `1/`–`9/` zawierają 72 numerowane pliki wykładowe.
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
| 1 | Porównaj 1.1, 1.3 i 1.4; do właściwej wersji dodaj wywołania z tekstu. Listing 1.7 pokazuje celowo niezainicjalizowaną zmienną; błąd pojawi się po wywołaniu funkcji. Do 1.10 dodaj testy z tekstu w pliku `test_pages.py`. |
| 2 | Zacznij od 2.1, zachowaj katalog cen i zastąp definicję funkcji wariantem z tekstu. Dołącz kolejne funkcje oraz testy w `test_prices.py`. |
| 3 | Uruchamiaj poszczególne warianty osobno; 3.4 i 3.12 celowo naruszają kontrakt statyczny. |
| 4 | Rozbuduj 4.1 o import Callable i nową definicję z 4.2, następnie dodawaj zależne fragmenty. |
| 5 | Użyj definicji z 5.2 oraz 5.5 i rozwijaj je o kolejne fragmenty, zachowując importy i parametry typowe. |
| 6 | Porównaj 6.2–6.3 z 6.4 i 6.12; do właściwej wersji dodaj próby z tekstu. |
| 7 | Skopiuj 7.3 jako `druk.py` i wykonaj `python3 -m mypy --strict druk.py`. Oczekuj diagnostyki typu, nie wydruku programu. Następnie porównaj z 7.5. |
| 8 | Zacznij od 8.1–8.3, a następnie rozbuduj kontrakty i próby z tekstu, zachowując import TypedDict. 8.14 pokazuje odrębne rozwiązanie obiektowe. |
| 9 | Porównaj 9.1 i 9.2; pozostałe definicje oraz zależne fragmenty badaj w kolejności tekstu. |

W R07 analiza statyczna i wykonanie Pythona stanowią odrębne
doświadczenia. Raporty mypy zależą od wersji narzędzia, konfiguracji
i numerów linii; zachowujemy je w książce jako odrębne wyniki.
W R07 7.1 i R09 9.1 pozostawiono listing bez automatycznego wyniku,
aby zachować polecenie przewidywania wyniku po listingu.

## Doświadczenia E01–E18

Z katalogu `Adnotacje-typow-i-generyki/Code` przygotuj katalog prób.
W wybranym środowisku potrzebne są pytest 9.2.0 i mypy 2.4.1.

```bash
python3 -m pip install pytest==9.2.0 mypy==2.4.1
work=$(mktemp -d)
cp 1/1.15-measurement_contract.py "$work/measurement_contract.py"
cp 2/2.15-sample_lookup.py "$work/sample_lookup.py"
cp 2/2.16-test_sample_lookup.py "$work/test_sample_lookup.py"
cp 3/3.17-sample_index.py "$work/sample_index.py"
cp 3/3.18-test_sample_index.py "$work/test_sample_index.py"
cp 4/4.11-measurement_callbacks.py "$work/measurement_callbacks.py"
cp 4/4.12-test_measurement_callbacks.py "$work/test_measurement_callbacks.py"
cp 5/5.17-generic_selection.py "$work/generic_selection.py"
cp 5/5.18-test_generic_selection.py "$work/test_generic_selection.py"
cp 6/6.14-reading_journal.py "$work/reading_journal.py"
cp 6/6.15-test_reading_journal.py "$work/test_reading_journal.py"
cp 7/7.11-types_ok.py "$work/types_ok.py"
cp 7/7.12-types_bad.py "$work/types_bad.py"
cp 7/7.13-check_static.py "$work/check_static.py"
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
