# Modele danych w Pythonie

Rozdziały 1–10 zawierają samodzielne listingi dla Pythona 3.13–3.15.
Listingi E01–E20 mają własne programy. Uruchamiaj każdy plik osobno
poleceniem `python3` z odpowiednią ścieżką. Potrzebne są tylko moduły
biblioteki standardowej.

Próby V01–V08 oraz dodatkowy listing `TypedDict(closed=True)` są
w tekście. Wariant zamkniętego `TypedDict` wymaga Pythona 3.15.
Kod zapowiadany od 3.16 ma wariant zgodny z bieżącymi wersjami.

W próbie słabej referencji można dopisać `--memory`, aby zmierzyć
bieżące śledzone alokacje dwóch kolekcji. Próba zatwierdzania pliku
sama tworzy katalog tymczasowy i usuwa go po zakończeniu.

W katalogu Code wykonaj `python3 -m unittest discover -s tests`, a potem
`python3 -O -m unittest discover -s tests`. Testy korzystają z plików
w rozdziałach 3, 6, 7, 9 i 10. Przykład połączenia migawek z historią
znajdziesz w metodzie `test_snapshot_and_replay` w `tests/test_tom17.py`.
