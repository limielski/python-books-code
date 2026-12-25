# Introspekcja i dynamiczne mechanizmy Pythona

Uruchamiaj programy z katalogu Code, np. `python3 7/7.3-registry_failures.py`.
Zachowaj układ plików. Listing 7.3 wczytuje 7.2, a 9.3 wczytuje 9.2
z tego samego katalogu. Potrzebna jest wyłącznie biblioteka standardowa.

W Pythonie 3.13 i 3.14 pomiń pliki 2.5 i 3.2 przeznaczone dla 3.15.
Warianty dla starszych wersji to 2.6 i 3.3. Próby V01, V02 i V03
znajdziesz odpowiednio w 5.5, 6.6 i 8.5. Gałąź 3.16 ma charakter
przedpremierowy.

Aby sprawdzić liczbę wywołań, stany generatorów i granice działania
inspektora, uruchom w katalogu Code oba polecenia.

```sh
python3 -m unittest discover -s tests
python3 -O -m unittest discover -s tests
```
