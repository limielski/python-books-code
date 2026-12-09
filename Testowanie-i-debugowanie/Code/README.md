# Kod przykładów — tom 9 „Testowanie i debugowanie”

Pliki z numerem rozdziału i listingu można skopiować pod nazwy używane
przez import i odkrywanie testów. R01 używa samego Pythona. Pozostałe
kontrole wykonaj w środowisku zawierającym pytest 9.2.0.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install pytest==9.2.0
```

Z katalogu `Testowanie-i-debugowanie/Code` przygotuj komplet do wspólnej
regresji E03–E18. Polecenia składają zależności w jednym katalogu prób.

```bash
work=$(mktemp -d)
cp 2/2.8-test_tank.py "$work/test_tank.py"
cp 3/3.11-sample_store.py "$work/sample_store.py"
cp 3/3.12-test_boundaries.py "$work/test_boundaries.py"
cp 4/4.9-test_station_rejection.py "$work/test_station_rejection.py"
cp 5/5.9-test_station_fixtures.py "$work/test_station_fixtures.py"
cp 6/6.9-measurement_console.py "$work/measurement_console.py"
cp 6/6.10-test_controlled_console.py "$work/test_controlled_console.py"
cp 7/7.11-trace_station.py "$work/trace_station.py"
cp 7/7.12-test_trace_station.py "$work/test_trace_station.py"
cp 8/8.7-refactored_console.py "$work/refactored_console.py"
cp 8/8.8-test_console_contract.py "$work/test_console_contract.py"
cp 9/9.6-test_lab_project.py "$work/test_lab_project.py"
cp 9/9.7-run_lab_report.py "$work/run_lab_report.py"
PYTHON="$PWD/.venv/bin/python"
(cd "$work" && "$PYTHON" -m pytest -q)
(cd "$work" && "$PYTHON" run_lab_report.py report.json)
(cd "$work" && "$PYTHON" trace_station.py --debug)
```

Próba E01–E02 działa bez dodatkowych pakietów.

```bash
python3 1/1.13-check_station_session.py
```

Przykład z opcją `--debug` jest interaktywny. W R07 opisano polecenia
dla dwóch punktów zatrzymania. Do automatycznych prób należy
`test_trace_station.py`, w którym punkty zatrzymania rejestruje
kontrolowana funkcja. Uruchomienie `trace_station.py` bez flagi
celowo kończy się wyjątkiem.

Raport JSON obejmuje projekt R09. Cała wspólna regresja jest wykonywana
osobnym wywołaniem pytest. Nowy raport wymaga ścieżki, która jeszcze
nie zawiera pliku. 
