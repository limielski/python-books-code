# Kod przykładów — tom 6 „Dziedziczenie i nadpisywanie metod”

Katalogi `1/`–`9/` zawierają przykłady wykładowe i projekt końcowy.
Nazwa `<rozdział>.<listing>-<nazwa>.py` podaje numer listingu w książce.
Numery zajęte przez listingi inline nie mają osobnego pliku.

`BookCodeWithGeneratedResult` dołącza wyniki w katalogu kompilacji LBT.
`BookCodeFileListing` pokazuje kod bez automatycznego wyniku.
Przykłady 1.6, 3.2 i 4.6 celowo zgłaszają `AttributeError`, a 6.3
zgłasza `TypeError` z powodu sprzecznej kolejności MRO.

W ośmiu przykładach (1.8, 3.5, 4.5, 5.1, 6.2, 7.3, 8.1 i 8.4)
wynik próby zależy od instrukcji `assert`. Uruchamiaj je bez opcji `-O` i `-OO`
oraz bez ustawienia `PYTHONOPTIMIZE`. Jeśli asercje są wyłączone, skrypt
zatrzyma się z wyjaśnieniem przed rozpoczęciem próby.

- R01 obejmuje rozróżnienie typu odbiorcy od miejsca zdefiniowania metody
  (E01), odczyt odziedziczonego ustawienia (E02) i próbę jednego kontraktu
  dla trzech klas (1.8).
- R02 obejmuje nadpisany raport (E03), literówkę w nazwie (E04), dwie
  niezgodne sygnatury (2.6) i wybór implementacji wewnątrz metody bazy
  (2.8). Listing 2.9 pokazuje działanie przykładu z `typing.override`
  przy zwykłym uruchomieniu. Sprawdzenie zamiaru nadpisania jest osobnym
  zadaniem narzędzia do analizy typów.

- R03 obejmuje brak wspólnych pól (E05), zachowanie walidacji i osobne
  listy (E06), kolejność inicjalizacji, wczesne wywołanie nadpisanej
  metody i zachowanie przy wyjątku. Wynik listingu 3.12 zmienia się od
  Pythona 3.14: `copy` i `pickle` obsługują obiekty `super`. Listing 3.13 pokazuje, jak użyć
  `datetime.now(UTC)` przy inicjalizacji znacznika czasu.

- R04 pokazuje wybór metody w pętli (E07), kontrakt rejestru (E08) oraz
  sprawdzanie zgodności liczby wzorców i mierników. Listing 4.8 używa
  `map(..., strict=True)` od Pythona 3.14 oraz odpowiednika z `zip` w 3.13.
- R05 rozdziela kontrolę rodziny mierników (E09) od przyjmowania raportu
  od dowolnego dostawcy (E10). Listing 5.7 rejestruje ostrzeżenia, a 5.8
  pokazuje poprawkę z jawnym `@runtime_checkable` na protokole pochodnym.

- R06 obejmuje diament i MRO (E11), współpracę metod przez `super()`
  (E12), przekazywanie argumentów i ograniczenia łączenia baz. Listing 6.9
  pokazuje dostępność `typing.disjoint_base` od Pythona 3.15.
- R07 pokazuje błędne dopuszczenie panelu do kalibracji (E13) i delegowanie
  do rejestru pomiarów (E14).
- R08 sprawdza zastępowalność specjalizacji (K1) i wymianę czujnika (K2).
  Listing 8.5 pokazuje atrybut klasowy jako zamiennik dla stałej wartości
  po usunięciu obsługi łączenia `@classmethod` z `@property`.

- R09 zawiera model rejestru (E15), program sterujący i próby (E16).
  Uruchamiaj je z katalogu tomu poleceniami:
  `python3 Code/9/9.3-meter_registry.py`,
  `python3 Code/9/9.5-run_inspection.py` oraz
  `python3 Code/9/9.6-verify_meter_registry.py -v`.
  Pliki 9.3, 9.5 i 9.6 powinny znajdować się w tym samym katalogu.
  W 9.5 wpisuj po jednym poleceniu w wierszu. Przykładowa kolejność to
  `sprawdz`, `wybierz`, `uzupelnij`, `raport`, `zatwierdz`, `koniec`.
  Listing 9.6 uruchamia 14 prób (10 modelu i 4 sterowania). W ćwiczeniu
  z trzecim miernikiem porównaj pełne raporty. Zaktualizuj oczekiwany
  zapis w teście wymiany klas po dodaniu urządzenia do fabryki.

Wynik modelu jest generowany z programu 9.3. Listing 9.4 zawiera przewidywania dla trzech prób z jednym wkładem. Oznaczenia E01–E16 oraz K1–K2 odpowiadają spisowi tomu.
