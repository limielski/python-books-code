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
| 1 | Połącz 1.1, 1.4 i 1.5 w `reports.py`. Obok zapisz 1.8 jako `test_reports.py`. Użyj 1.2, 1.6 i 1.7 do porównania wyników z 1.3. |
| 2 | Uruchom oddzielnie 2.1 z 2.2–2.3 oraz 2.4–2.6. W `test_loans.py` połącz 2.4, 2.5 i 2.12. Próby mapowania połącz w kolejności 2.7 i 2.8 dla 3.15 albo 2.9 i 2.8 dla 3.13–3.14. Wybierz 2.10 lub 2.11 odpowiednio do wersji. |
| 3 | Sprawdź osobno 3.1–3.2 i 3.3–3.6. W `test_office.py` umieść 3.3, 3.4 i 3.7. |
| 4 | Porównaj 4.1–4.3 z 4.1 i 4.4–4.6. W `test_delivery.py` umieść 4.1, 4.4, 4.5, 4.7 i 4.8. |
| 5 | Wypróbuj 5.1–5.5. W `test_temperature.py` połącz 5.1, 5.2, 5.6, 5.7, 5.5 i 5.8 w tej kolejności. Nowszy adapter z 5.7 zastępuje 5.4. Przetestuj także 5.9. |
| 6 | Prześledź 6.1–6.7. W `test_report.py` umieść 6.1, 6.3 i 6.11. Przykład raportu opcjonalnego z 6.8 uruchom w osobnym pliku. Przed definicjami wstaw `MISSING = sentinel("MISSING")` w Pythonie 3.15 lub `MISSING = object()` w 3.13–3.14. Próby 6.9 (3.15) i 6.10 (wariant z `object`) uruchamiaj niezależnie. |
| 7 | W `test_repair.py` umieść wyłącznie klasę `Contact` z 7.1, cały listing 7.3 wraz z `prepare_message`, klasę `PreferredCustomer` z 7.4 i cały listing 7.15. Przykłady importów przygotuj oddzielnie według instrukcji poniżej. |
| 8 | W `test_ticket.py` umieść 8.1, 8.3, 8.4, 8.5 i 8.6. Próbę 8.2 wykonaj z definicjami z 8.1. |
| 9 | Porównaj 9.1–9.3 z 9.1 i 9.4–9.7. W `test_operations.py` umieść 9.1 i 9.4–9.8. W **osobnym** pliku `sessions.py` umieść 9.9 lub 9.11 zależnie od wersji, a poniżej 9.10. Nowe `note` i `measure` operują na liście. Nie dopisuj ich do testów klasy `Workshop`. |

Jeżeli tekst wskazuje polecenie pytest, wykonaj je na złożonym
pliku testowym, np. `python3 -m pytest -v test_reports.py`.
Nie traktuj samego zaimportowania definicji jako wykonania testu.

## Próby importu w rozdziale 7

Skopiuj 7.5 jako `organizer.py` i 7.6 jako `application.py` do jednego
katalogu i uruchom `python3 application.py`. W innym katalogu zapisz
7.7 jako `a.py` i 7.8 jako `b.py`. Uruchom `python3 -c "import a"`.
W tym przypadku oczekujemy błędu cyklicznego importu.

Zapisz 7.9 jako `t10_report_backend.py` w nowym katalogu.
Obok umieść każdy z wybranych przykładów 7.10–7.14 w osobnym pliku.
Uruchom każdy z nich w nowym procesie. Listingi 7.11 i 7.13 wymagają
składni Pythona 3.15. W 7.13 i 7.14 celowo brakuje opcjonalnego modułu.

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
cp 5/5.10-numbered_storage.py "$work/numbered_storage.py"
cp 5/5.11-test_storage_adapter.py "$work/test_storage_adapter.py"
cp 6/6.12-station_dependencies.py "$work/station_dependencies.py"
cp 6/6.13-test_station_dependencies.py "$work/test_station_dependencies.py"
cp 7/7.16-lowest_reading.py "$work/lowest_reading.py"
cp 7/7.17-test_reading_contract.py "$work/test_reading_contract.py"
cp 8/8.7-test_calibration_policy_cost.py "$work/test_calibration_policy_cost.py"
cp 9/9.12-lab_session.py "$work/lab_session.py"
cp 9/9.13-test_lab_session.py "$work/test_lab_session.py"
(cd "$work" && python3 -m pytest -q)
```

Dany rozdział możesz wybrać przez nazwę jednego pliku testowego podanego
w listingu. Osobne próby składni 3.15 uruchamiaj zgodnie z podpisanymi
wariantami w tekście rozdziałów 2, 6, 7 i 9.

Pełny zestaw obejmuje 58 przypadków. Testy samego projektu z rozdziału 9
obejmują 9 z nich. W przygotowanym wyżej katalogu uruchom je poleceniem
`(cd "$work" && python3 -m pytest -q test_lab_session.py)` w tej samej sesji
terminala. Jeśli interesuje cię tylko projekt, wystarczy skopiować pięć
plików z listingów 2.13, 3.8, 5.10, 9.12 i 9.13 pod nazwami podanymi powyżej.
