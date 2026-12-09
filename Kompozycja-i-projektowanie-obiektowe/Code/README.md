# Kod przykładów — tom 10 „Kompozycja i projektowanie obiektowe”

Katalogi `1/`–`9/` zawierają 47 numerowanych plików wykładu i doświadczeń.
Nazwa `<rozdział>.<listing>-<nazwa>.py` wskazuje numer listingu;
luki odpowiadają fragmentom inline. Pliki zawierają dokładnie kod
pokazany w książce: nie wszystkie są samodzielnymi aplikacjami.
Definicje klas, warianty implementacji i moduły zależne od innych
plików mają listing bez automatycznego wyniku.

W tym tomie wynik doświadczenia jest zwykle sprawdzany asercją,
a nie wypisywany na ekran. Nie dopisujemy `print()` do takich
przykładów. Wyniki w książce generują tylko listingi, które mają takie oznaczenie.

## Praca z kodem wykładowym

Pracuj na kopiach w osobnym katalogu ćwiczeń. Składaj program
z numerowanych plików i następujących po nich fragmentów inline
w kolejności podanej w tekście. Konkurencyjne wersje tych samych
klas lub funkcji zastępuj, zamiast łączyć je bezrefleksyjnie.
Nazwy modułów importowanych w przykładach zachowaj zgodnie z tekstem.
W razie potrzeby przygotuj pytest w środowisku ćwiczeń.

| Rozdział | Przygotowanie przykładu |
| --- | --- |
| 1 | Połącz definicje 1.1, 1.4 i 1.5 w `reports.py`. Fragmenty 1.2, 1.6 i 1.7 służą do demonstracji. Skopiuj 1.8 do `test_reports.py` obok `reports.py`. |
| 2 | Najpierw 2.1 i próby 2.2–2.3; potem 2.4 i 2.5 oraz próby i testy z tekstu. |
| 3 | Porównaj 3.1 z rozwiązaniem opartym na 3.3–3.4; dodaj odpowiednie próby i testy z książki. |
| 4 | Użyj danych 4.1 i kodu 4.2, a potem 4.4–4.5 oraz fragmentów 4.6–4.8; testy umieść zgodnie z tekstem w `test_delivery.py`. |
| 5 | Użyj 5.1 i 5.2 oraz ręcznego dostosowania i pierwszego adaptera z tekstu. Następnie dodaj 5.6 i zastąp definicję adaptera przez 5.7; testy umieść w `test_temperature.py`. |
| 6 | Zacznij od 6.1, rozbuduj o 6.2, następnie dodaj 6.3–6.8 według wykładu. |
| 7 | Porównaj 7.1 i 7.3 wraz z odpowiednimi próbami; testy zapisz w `test_repair.py`. Przykład importów: skopiuj 7.5 jako `organizer.py`, 7.6 jako `application.py` w jednym katalogu i uruchom `python3 application.py`. W osobnym katalogu skopiuj 7.7 jako `a.py` i 7.8 jako `b.py`; cykliczny import jest celowym błędem. |
| 8 | Porównaj 8.1 i 8.2 z 8.3 oraz 8.4. Testy z tekstu umieść w `test_ticket.py`. |
| 9 | Porównaj 9.1–9.2 z rozwiązaniem 9.4–9.5, zachowując klasę Workshop; dodaj fragmenty konfiguracji, rozszerzeń i testów z tekstu w `test_operations.py`. |

Jeżeli tekst wskazuje polecenie pytest, wykonaj je na złożonym
pliku testowym, np. `python3 -m pytest -v test_reports.py`.
Nie traktuj samego zaimportowania definicji jako wykonania testu.

## Doświadczenia E01–E18

Z katalogu `Kompozycja-i-projektowanie-obiektowe/Code` skopiuj pliki do
wspólnego katalogu prób. Do regresji wystarczy Python 3.13–3.15 ze
środowiskiem zawierającym pytest 9.2.0.

```bash
work=$(mktemp -d)
cp 1/1.9-test_station_components.py "$work/test_station_components.py"
cp 2/2.13-sample_storage.py "$work/sample_storage.py"
cp 2/2.14-test_sample_storage.py "$work/test_sample_storage.py"
cp 3/3.8-processing_station.py "$work/processing_station.py"
cp 3/3.9-test_delegated_processing.py "$work/test_delegated_processing.py"
cp 4/4.9-test_power_policies.py "$work/test_power_policies.py"
cp 5/5.11-numbered_storage.py "$work/numbered_storage.py"
cp 5/5.12-test_storage_adapter.py "$work/test_storage_adapter.py"
cp 6/6.14-station_dependencies.py "$work/station_dependencies.py"
cp 6/6.15-test_station_dependencies.py "$work/test_station_dependencies.py"
cp 7/7.17-lowest_reading.py "$work/lowest_reading.py"
cp 7/7.18-test_reading_contract.py "$work/test_reading_contract.py"
cp 8/8.7-test_calibration_policy_cost.py "$work/test_calibration_policy_cost.py"
cp 9/9.13-lab_session.py "$work/lab_session.py"
cp 9/9.14-test_lab_session.py "$work/test_lab_session.py"
(cd "$work" && python3 -m pytest -q)
```

Dany rozdział możesz wybrać przez nazwę jednego pliku testowego podanego
w listingu. Osobne próby składni 3.15 uruchamiaj zgodnie z podpisanymi
wariantami w tekście rozdziałów 2, 6, 7 i 9.
