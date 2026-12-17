# Code — przykłady wykładowe tomu 5

Katalogi `1/`–`12/` odpowiadają rozdziałom w kolejności publikacji. Nazwa
`<rozdział>.<listing>-<nazwa>.py` podaje widoczny numer listingu. Niektóre
numery są zajęte przez listingi wbudowane w książkę, więc mogą występować luki.

Każdy plik jest samodzielnym przykładem lub materiałem do ćwiczenia.
`BookCodeWithGeneratedResult` dołącza wynik podczas kompilacji LBT. Wyniki
trafiają do katalogu kompilacji. `BookCodeFileListing` pokazuje kod bez
automatycznego wyniku. Dotyczy to między innymi definicji bez wydruku,
przykładów z celowym błędem, ćwiczeń oraz przykładów, których przewidywany
lub oczekiwany wynik ma w książce osobny podpis.

- W R01 przykłady 1.9 i 1.10 sprawdzają migawkę zapasu i osobne przebiegi zamówienia. W 1.9 wariant z `frozendict` jest używany od Pythona 3.15.
- W R02–R03 są przykłady bez wydruku i ćwiczenia z celowymi wyjątkami.
  `2/2.11-exercise_missing_attribute.py` i
  `3/3.12-exercise_incomplete_initialization.py` celowo zgłaszają `AttributeError`. W R03 listingi 3.10–3.11 sprawdzają warunki początkowe i niezależność list historii.
- W R04 ćwiczenie `4/4.10-exercise_fix_method.py` celowo zgłasza `TypeError`. Listingi 4.8–4.9 pokazują zachowanie związanej metody oraz różnicę między funkcją przypisaną do klasy i funkcją przypisaną do instancji.
- W R05 listingi 5.1–5.2 pokazują domyślną reprezentację zależną od uruchomienia. M01/M02 porównują opis jednego odczytu i listy odczytów. W listingu 5.8 różni się tekst zwracany przez `repr(ImportError(...))` w Pythonie 3.15. Listing 5.9 porównuje zwykły odczyt atrybutu z wyszukiwaniem metody specjalnej.
- W R06 listing 6.9 porównuje kolejność obliczenia adnotacji w Pythonie 3.13 oraz 3.14–3.15. Listing 6.10 rozkłada `+=` na zmianę listy i zapis odwołania. Wynik ćwiczenia 6.11 najpierw przewiduje czytelnik.
- W R07 listing 7.10 pokazuje alias wartości `Enum` dostępny od 3.13. Listing 7.11 sprawdza poprawne i odrzucone żądania, a 7.13 porównuje ilość żądaną z faktycznie pobraną.
- W R08 listing 8.7 ma wynik podany osobno. W 8.13 kopia głęboka katalogu zachowuje odwołania do wspólnej kopii zasobnika. Pozostałe przykłady rozróżniają tożsamość, żywe odwołania i płytką kopię listy.
- W R09 listing 9.12 sprawdza własność i jednorazowe użycie wkładu oraz zachowanie po odmowie.
- W R10 listing 10.10 pokazuje zmianę wewnętrznej historii przez alias. 10.11 to ćwiczenie o zależności zapasu i pojemności.
- W R11 listing 11.1 zawiera całe studium D01, a 11.2 porównuje zastosowanie `copy.replace()` i `_replace()` do nazwanego rekordu.
- W R12 listing 12.9 definiuje model, 12.11 uruchamia interaktywny program, a 12.12 weryfikuje model oraz całe przebiegi bez terminala. Uruchamiaj te pliki z katalogu tomu poleceniami `python3 Code/12/12.9-stocktake_model.py`, `python3 Code/12/12.11-stocktake_controller.py` i `python3 Code/12/12.12-verify_stocktake.py`. Trzy pliki powinny znajdować się w tym samym katalogu. Weryfikacja obejmuje też uszkodzenie ilości materiału przez alias wkładu.

Programy sprawdzające 7.11, 9.12, 12.3 i 12.12 wymagają aktywnych asercji.
Uruchamiaj je bez opcji `-O` i `-OO` oraz bez zmiennej `PYTHONOPTIMIZE`.
Jeśli asercje są wyłączone, program przerwie próbę z wyjaśnieniem.

Identyfikatory doświadczeń E01–E20, M01–M02 i D01 odpowiadają spisowi tomu.
