# Kod przykładów — tom 9 „Testowanie i debugowanie”

Pliki z numerem rozdziału i listingu można skopiować pod nazwy używane
przez import i odkrywanie testów. R01 używa samego Pythona. Pozostałe
kontrole wykonaj w środowisku zawierającym pytest 9.2.0. Zacznij w katalogu
`Testowanie-i-debugowanie/Code`.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install pytest==9.2.0
```

Wykonuj kolejne polecenia w tej samej sesji terminala.
Zmienna `work` wskaże pusty katalog do prób. W każdym poleceniu `cp`
pierwsza ścieżka identyfikuje listing, a druga podaje nazwę po skopiowaniu.
Najpierw przygotuj pięć plików z rozdziałów 3, 6, 8 i 9.

```bash
work=$(mktemp -d)
PYTHON="$PWD/.venv/bin/python"
cp 3/3.8-sample_store.py "$work/sample_store.py"
cp 6/6.9-measurement_console.py "$work/measurement_console.py"
cp 8/8.7-refactored_console.py "$work/refactored_console.py"
cp 9/9.5-test_lab_project.py "$work/test_lab_project.py"
cp 9/9.6-run_lab_report.py "$work/run_lab_report.py"
(cd "$work" && "$PYTHON" -m pytest -q)
(cd "$work" && "$PYTHON" run_lab_report.py report.json)
```

Oczekuj 7 zaliczonych testów. W `report.json` znajdziesz dwa etapy.
Pierwszy obejmuje jeden test modelu. Drugi obejmuje sześć testów konsoli
i logowania, z wyłączeniem testu modelu. Sprawdź również liczby zaliczonych
i pominiętych prób w obu podsumowaniach. Raport ma chronić poprzednie
wyniki. Przy kolejnym uruchomieniu podaj inną nazwę, np. `report-2.json`.
Opcja `--timeout` ustala dodatni, skończony limit w sekundach dla każdego
etapu z osobna. Domyślna wartość wynosi 30.

Do pełnej próby E03–E18 dodaj osiem plików. Moduł `trace_station.py`
z listingu 7.10 jest potrzebny także przy automatycznym uruchomieniu.

```bash
cp 2/2.6-test_tank.py "$work/test_tank.py"
cp 3/3.9-test_boundaries.py "$work/test_boundaries.py"
cp 4/4.9-test_station_rejection.py "$work/test_station_rejection.py"
cp 5/5.8-test_station_fixtures.py "$work/test_station_fixtures.py"
cp 6/6.10-test_controlled_console.py "$work/test_controlled_console.py"
cp 7/7.10-trace_station.py "$work/trace_station.py"
cp 7/7.11-test_trace_station.py "$work/test_trace_station.py"
cp 8/8.8-test_console_contract.py "$work/test_console_contract.py"
(cd "$work" && "$PYTHON" -m pytest -q)
```

W katalogu jest teraz 13 plików Pythona. Oczekuj 51 zaliczonych testów.
Skrypt `run_lab_report.py` nadal bada tylko 7 testów projektu z rozdziału 9.
Pozostałe 44 uwzględnia pełne wywołanie pytest.

## Próby osobne

E01–E02 działają bez dodatkowych pakietów.

```bash
python3 1/1.12-check_station_session.py
```

Do interaktywnego doświadczenia E14 użyj pełnego katalogu prób.

```bash
(cd "$work" && "$PYTHON" trace_station.py --debug)
```

Przy obu zatrzymaniach wpisz kolejno `p command`, `up`, `p station.ready`,
`p len(station.samples)`, `down` i `continue`. Za pierwszym razem odczytasz
`False` i 0, za drugim `True` i 1. Bez opcji `--debug` program celowo kończy
się wyjątkiem z E13. W testach automatycznych zatrzymania rejestruje
funkcja pomocnicza z `test_trace_station.py`.
