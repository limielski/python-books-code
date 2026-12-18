# Kod wykładu — Tom 7

## Rozdziały 1–3

Pracuj na kopiach i uruchamiaj doświadczenia importu w świeżym
procesie, na przykład `python3 -E -B nazwa.py`. Samodzielne listingi
1.1, 1.2, 1.7, 2.3, 4.10, 5.12, 5.19 i 7.2 mają generowane wyniki.
Numery nazw plików odpowiadają listingom. Pliki pomocnicze o nazwach
bez numerów służą do przygotowania pakietów. Skrypty z asercjami uruchamiaj
bez opcji -O i -OO. Użyj Pythona 3.15 do całego zestawu. W 3.13 i 3.14
pomiń składnię leniwych importów oznaczoną poniżej.

W poleceniach z katalogu tomu przyjmujemy, że widać w nim podkatalog
`Code`. Do ręcznego uruchamiania skróconymi nazwami kopiuj pliki do
katalogów prób zgodnie z poniższymi instrukcjami.

- **R01.** Dla kalibracji zapisz pliki 1.3–1.6 jako `kalibracja.py`,
  `odczyty.py`, `czujnik.py` i `proba.py`. Dla E01 i E02 zapisz 1.8–1.11
  jako `wklad.py`, `stanowisko.py`, `zespol.py` i `serwis.py`. Porównaj
  wydruki 1.7 i serwisu poleceniem `diff -u`. W ćwiczeniu 1.7.3
  dodaj C z ładunkiem 70 w obu fabrykach (1.7 i 1.10). Do kolejnych
  rozdziałów zachowaj wersję z dwoma stanowiskami.
- **R02.** Zapisz 2.1 jako `t7r02_probe.py`, a 2.3 jako `punkt_startu.py`.
  Skrypty 2.2–2.10 i 2.16 uruchamiaj bez zmiany nazw. Plik
  `t7r02_absent_module.py` ma pozostać niedostępny w tych próbach.
  W katalogu serwisu zapisz 2.11 jako `start_stanowisk.py` i uruchom 2.12.
  Zapisz 2.13 jako `raport.py` i uruchom 2.14 oraz 2.15 bez argumentu
  i z `--report`. Jawna składnia leniwa w 2.6, 2.9 i 2.15 wymaga Pythona 3.15.
  Deklaracja w 2.8 ma wspólną składnię, ale w starszych wersjach
  import jest natychmiastowy. Listing 2.16 używa `__spec__.cached`.
- **Próba 2.17.** W osobnym katalogu obok `2.17-retry_failed_import.py`
  zapisz w `pomoc.py` instrukcję `print("pomoc")`. W `wadliwy.py` umieść
  kolejno `import pomoc` i w drugim wierszu `raise RuntimeError("brak konfiguracji")`.
  Uruchom program tylko raz. Obie próby importu wykonują się w tym samym procesie.
- **R03.** Dla prób 3.1–3.7 przygotuj `t7r03_lab/pomiar/` i
  `t7r03_namespace/`. Zapisz 3.1 i `3/measure_init.py` jako `__init__.py` w pakiecie głównym
  i podpakiecie. Zapisz 3.2 jako `czujnik.py` w podpakiecie i w
  `t7r03_namespace/`, bez pliku inicjalizacyjnego w tym drugim katalogu.
  Zapisz 3.5 jako `t7r03_lab/pomiar/rezerwa.py`. Uruchom 3.3, 3.4,
  3.6, 3.7 i 3.11 obok tych pakietów.
- **Migracja E05–E06.** Przygotuj `t7r03_service/model/` z pustymi
  plikami `__init__.py` w obu katalogach. Skopiuj do `model/` pliki
  `wklad.py`, `stanowisko.py` i `zespol.py`. W kopii `zespol.py`
  zmień import na `from t7r03_service.model.stanowisko import Station`.
  Kopię `raport.py` umieść w pakiecie głównym. Zachowaj obok pakietu
  płaskie moduły i zapisz 2.14 jako `stary_start.py`, a 3.8 jako
  `nowy_start.py`. Uruchom oba z flagą `--report` i bez niej,
  a następnie uruchom 3.9. W ćwiczeniu 3.9.3 po zmianie B na 30
  w obu fabrykach zaktualizuj oba oczekiwane raporty i ustaw `expected_index = 1`.
  Oryginalny wariant z remisem zachowaj do R04.
- **Próba 3.10.** Przygotuj `polnoc/t7r03_shared/` i `poludnie/t7r03_shared/`
  bez plików inicjalizacyjnych. Użyj 3.2 jako `czujnik.py` w pierwszym
  i `zapas.py` w drugim. Uruchom skrypt obok katalogów nadrzędnych.

## Rozdziały 4–6

### R04

- Przygotuj `t7r04_lab/pomiar/`. Zapisz `4/root_init.py` jako `t7r04_lab/__init__.py`
  i 4.1, 4.2, 4.5 jako `north.py`, `south.py`, `relative.py` w podpakiecie.
  Rozpocznij od pustego `pomiar/__init__.py` i wykonaj 4.3, 4.4, 4.6.
  Potem zapisz 4.7 jako `pomiar/__init__.py` i uruchom 4.8–4.10.
- Dla E07 pracuj w kopii katalogu serwisu z R03. Zapisz 4.11 jako
  `t7r03_service/model/__init__.py` i uruchom 4.12.
- Zapisz 4.13–4.15 jako `raport_stanowiska.py`, `raport_zespolu.py`
  i `raporty.py` w `t7r03_service/`. Listing 4.16 zapisz jako
  `serwis_aliasy.py` obok pakietu. Uruchom go w świeżych procesach
  bez opcji, z `--station`, z `--group` i z obiema opcjami.

### R05

- Dla próby błędnej zapisz 5.1 jako `cycle_a.py` i 5.2 jako
  `cycle_b.py`, uruchom 5.3. W próbie poprawnego cyklu zastąp A/B
  plikami 5.4/5.5 i uruchom 5.6. Dla próby odroczenia użyj A z 5.7
  lub, wyłącznie w Pythonie 3.15, z 5.8, oraz B z 5.2. Do próby bez
  cyklu zapisz 5.9 jako `common.py` i 5.10 jako `adjustment.py`
  i uruchom 5.11. Pliki 5.12 i 5.19 są samodzielnymi przykładami.
- Dla E09 przygotuj `t7r05_bledny/` z pustym `__init__.py`. Zapisz
  5.13 i 5.14 jako `koordynacja.py` i `raport.py`. Uruchom 5.15
  obok pakietu raz z argumentem `koordynacja` i raz z `raport`.
- Dla E10 w kopii serwisu z R04 zapisz 5.16 i 5.17 jako
  `t7r03_service/fabryka.py` i `t7r03_service/serwis.py`. Uruchom 5.18
  obok pakietu i płaskiej kopii `stanowisko.py` z R01.

- **Próba 5.20.** Uruchom `5.20-optional_dependency.py` w oddzielnym
  katalogu bez modułu `dodatek`, potem z plikiem `dodatek.py` zawierającym
  `import brakujaca_zaleznosc`. Drugi przebieg powinien zgłosić brak zależności.

### R06

- W osobnym przykładzie utwórz `t7r06_lab/`. Skopiuj `6/lab_init.py` jako
  `__init__.py`, 6.1 jako `context.py`, 6.2 jako `calibration.py`,
  6.3 jako `reading.py`, 6.4 jako `cli.py`, 6.5 jako `__main__.py`
  i 6.7 jako `location.py`. Zapisz 6.6 jako `launcher.py` obok
  pakietu. Uruchom skrypty i moduły zgodnie z poleceniami w rozdziale.
  Próby z `-P` i `-I` zakładają, że pakiet jest dostępny wyłącznie
  w katalogu źródłowym. Listing 6.13 uruchom obok pakietu.
- Dla E11 i E12 rozszerz serwis z R05. Zapisz 6.8–6.10 jako
  `inspekcja.py`, `cli.py` i `__main__.py` w `t7r03_service/`.
  Zapisz 6.11 jako `serwis.py` obok pakietu. Z katalogu nadrzędnego
  uruchom `python3 -E -B -m t7r03_service` oraz `python3 -E -B serwis.py`.
  Sprawdź flagi `--station` i `--group`. Uruchom 6.12 obok pakietu.

- **Próba 6.14.** W osobnym katalogu przygotuj `lab/__init__.py`
  (pusty plik). Zapisz `6.14-class_identity.py` jako `lab/probe.py`.
  Z katalogu zawierającego `lab` wykonaj `python3 -E -B -m lab.probe`.

## Środowiska i instalacja

W R07 pracuj w nowym katalogu. Utwórz środowiska a i b według wykładu.

- Skopiuj `7.1-environment.py` jako `environment.py` i uruchom oboma interpreterami.
- Uruchom `python3 7.2-two_readings.py` w katalogu z tym plikiem. W E13 otrzymasz kolejno `A 42`, `B 43` i `A 42`.
- Skopiuj `7.3-startup_probe.py` jako `startup_probe.py`. W wierszu Paired w wersjach 3.13–3.14 zobaczysz Legacy, w 3.15 Modern. Obie próby tworzą własne środowiska tymczasowe. Ostatnia wymaga macOS lub Linuksa.

W ćwiczeniu 8.2.1 odczytaj najpierw zablokowaną wersję. W kopii projektu
sprawdź osobno zakres, który ją dopuszcza, i taki, który ją wyklucza.

W R08 przejdź do nowego katalogu i utwórz w nim świeże a i b.
Numery katalogów Code odpowiadają rozdziałom. Nazwy pakietów
`t7r07_lab`, `t7r08_lab` i `t7r09_lab` pozostają stałe w R08, R09 i R10.

- `8.4-calibration.py` → `calibration/src/t7r07_calibration/__init__.py`
- `lab_init.py` → `lab/src/t7r07_lab/__init__.py`
- `8.6-cli.py` → `lab/src/t7r07_lab/cli.py`
- `8.7-package_main.py` → `lab/src/t7r07_lab/__main__.py`

Przepisz oba pliki pyproject.toml, build-requirements.txt i requirements.txt z rozdziału 8. Pobierz przypięte koło setuptools z weryfikacją skrótu do wheels. Zbuduj lokalne koła i zainstaluj je w a wyłącznie z wheels. Nie publikuj na PyPI. W E14 sprawdź zawartość obu kół oraz wyniki uruchomień z pustego katalogu. Zachowaj środowisko b bez instalacji jako próbę kontrolną.

## Zasoby i projekt końcowy

W R09 w świeżym katalogu prób przygotuj projekt `src/t7r08_lab/dane/`.
Skopiuj plik `9/lab_init.py` i przykłady 9.2–9.4 oraz 9.7 odpowiednio jako `__init__.py`,
`relative_data.py`, `adjacent_data.py`, `package_data.py` i
`path_consumer.py` wewnątrz pakietu. Pliki 9.5, 9.6, 9.8 i 9.9
zapisz w src jako `compare_readers.py`, `anchor_probe.py`,
`zip_probe.py` i `export_reading.py`. W dane/kalibracja.json
zapisz JSON z listingu 9.1. Polecenia źródłowe wykonuj przez python3 -E -B,
z katalogu src lub z innego katalogu, wskazując ścieżkę skryptu.
Próba ZIP przyjmuje ścieżkę src jako argument, tworzy tymczasowe archiwum
i uruchamia odizolowany proces. Eksport wymaga jawnej ścieżki nowego
pliku w istniejącym katalogu, poza pakietem; nie nadpisuje pliku.
Próba anchor porównuje rzeczywiste zachowanie 3.13–3.15.
W korzeniu projektu umieść pyproject.toml i build-requirements.txt
z wykładu, zbuduj koło z przypiętym narzędziem i zainstaluj w nowym venv.
Nie generuj wyników tych plików pojedynczo przez BookCode.
Sprawdź cały układ poza katalogiem ze źródłami.

W E15–E16 rozróżnij brak zasobu, złą składnię JSON i błąd wartości.
Dla próby z niekompletnym kołem użyj osobnej kopii projektu i osobnego środowiska.

W ćwiczeniu 9.6.3 przed próbą ZIP w kopii pakietu dodaj `dane/jednostka.txt`
z literą V i końcem wiersza. Drugi zasób jest potrzebny tylko do tej próby.

W R10 w świeżym katalogu projektu utwórz `src/t7r09_lab/dane/`.
Skopiuj 10.1 jako `__init__.py`, 10.3 jako `model.py`, 10.4 jako
`settings.py`, 10.5 jako `measurement.py`, 10.6 jako `report.py`,
10.7 jako `cli.py` i 10.8 jako `__main__.py` wewnątrz pakietu.
10.10 zapisz jako `src/check_project.py`. JSON z 10.2 umieść w
`dane/kalibracja.json`, TOML z 10.9 w korzeniu projektu, przypięte
wymaganie budowania z 10.11 w build-requirements.txt. Ze źródeł:

```bash
(cd src && python3 -E -B -m t7r09_lab)
(cd src && python3 -E -B -m t7r09_lab --summary)
python3 -E -B src/check_project.py
```

W E17–E18 sprawdź trzy przełączniki: --summary, --total i --extra-reading.
Przeprowadź osiem kombinacji przez wejście pakietu, moduł cli i polecenie
lab-measure po zwykłej instalacji w świeżym venv, z obcego katalogu.
Zapisz kody wyjścia, oba strumienie i pochodzenie pakietu.
Kontrolę 10.10 uruchamiaj w świeżym procesie bez -O i -OO. W jednym
przebiegu sprawdza ona najpierw komplet opcji, potem samą sumę.
Przy `--total` oczekuj kolejno `Północ: 42`, `Północ: 43` i `Suma: 85`.
Spróbuj też `--help` (kod 0) i `--summmary` z trzema literami m (kod 2).
Nie generuj wyników tych plików pojedynczo przez BookCode.
