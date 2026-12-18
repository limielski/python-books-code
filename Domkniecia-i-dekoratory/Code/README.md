# Kod przykładów — tom 8 „Domknięcia i dekoratory”

Nazwy plików odpowiadają numerom listingów. Luki w numeracji należą do
listingów zapisanych w tekście. Katalogi `1/`–`8/` zawierają po jednym
samodzielnym programie sprawdzającym oba doświadczenia rozdziału.
Do uruchomienia kontroli użyj Pythona 3.13, 3.14 lub 3.15 bez opcji `-O` i `-OO`.
Przy optymalizacji Python pomija instrukcje `assert`. Programy kontrolne
sprawdzają tryb uruchomienia, zanim zaczną doświadczenie.

Do porównania kolejności dekoratorów w rozdziale 5 uruchom oddzielnie
`5/5.9-sensor_status_with_log.py` oraz `5/5.13-control_status_with_log.py`.
Każdy program wypisuje osiem wierszy. Sprawdź najpierw kolejność dwóch
komunikatów przygotowania, potem kolejność zdarzeń po `GOTOWE`.

| Doświadczenia | Plik |
| --- | --- |
| E01–E02 | `1/1.6-logged_measurements.py` |
| E03–E04 | `2/2.8-nested_measurement_report.py` |
| E05–E06 | `3/3.7-numbered_reports.py` |
| E07–E08 | `4/4.8-deferred_bound_method.py` |
| E09–E10 | `5/5.14-order_of_measurement_wrappers.py` |
| E11–E12 | `6/6.11-bound_method_metadata.py` |
| E13–E14 | `7/7.12-configured_measurement_logging.py` |
| E15–E16 | `8/8.12-logged_method_binding.py` |
| E17 | `9/9.9-meter_status.py` |
| E18 | `9/9.8-optional_call_tracing.py`, `9/9.9-meter_status.py`, `9/9.10-measurement_console.py`, `9/9.11-check_console_tracing.py` |

### Próba projektu końcowego

Z katalogu `Domkniecia-i-dekoratory/Code` przygotuj cztery moduły
pod nazwami używanymi przez import i uruchom kontrolę.

```bash
work=$(mktemp -d)
cp 9/9.8-optional_call_tracing.py "$work/tracing.py"
cp 9/9.9-meter_status.py "$work/meter_status.py"
cp 9/9.10-measurement_console.py "$work/measurement_console.py"
cp 9/9.11-check_console_tracing.py "$work/check_console.py"
python3 "$work/check_console.py"
```

Oczekiwany wydruk to `E18 OK`. Program porównuje wartości stanu,
tożsamość obiektów, tekst ekranu, podpowiedzi, wejście i log.
Próba z zapisem kończy się pomiarem 42, a próba bez zapisu zachowuje
wartość `None`. Osobny test wykrywa zwrócenie kopii obiektu.
Program rozróżnia koniec danych, wyjątek wejścia i awarie odbiorcy logu
przed wywołaniem akcji oraz po jej zakończeniu.

Niezależne listingi celowo zgłaszające wyjątek mają wyjaśnienie w wykładzie.
Wyniki generowane przez LBT dotyczą tylko listingów z takim oznaczeniem.
