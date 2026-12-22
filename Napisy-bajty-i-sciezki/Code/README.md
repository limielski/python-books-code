# Kod przykładów — tom 13 „Napisy, bajty i ścieżki”

Katalogi `1/`–`10/` zawierają 98 numerowanych plików Pythona.
Nazwa `<rozdział>.<listing>-<nazwa>.py` wskazuje numer listingu.
Luki odpowiadają fragmentom w tekście. Szesnaście samodzielnych
programów ma automatycznie generowany wynik. Przykład 4.18 pokazuje
m.in. znak procentu. W 4.19 porównasz znaczenie precyzji w formatach
`f` i `g`. Kodowania zależne od rodzimej kolejności bajtów,
ścieżki zależne od katalogu roboczego i systemu operacyjnego
oraz przykłady wymagające plików wejściowych nie otrzymują
automatycznego wyniku zależnego od komputera autora.

## Wybór wersji Pythona

Przykłady podstawowe działają od Pythona 3.13. Wybierz wariant
oznaczony w wykładzie dla swojego interpretera.

* Od 3.14 dostępne są listingi 4.22, 4.27, 5.20, 9.13 i 10.11.
  W Pythonie 3.13 skorzystaj odpowiednio z 4.24, 4.28, 5.22, 9.15 i 10.12.
* Listingi 1.37, 6.12 i 8.16 wymagają Pythona 3.15. Wcześniejsze wersje
  obejmują odpowiednio próby 1.39, 6.14 i 8.18. Zachowują one tylko
  te własności nowych mechanizmów, które opisano w rozdziałach.
* Listing 4.29 uruchom osobno. Na czas próby zmienia limit konwersji
  cyfr i przywraca poprzednią wartość w bloku `finally`.

## Praca z kodem wykładowym

Pracuj na kopiach w osobnym katalogu ćwiczeń. Składaj przykłady
z definicji i fragmentów inline zgodnie z tekstem. Przewiduj
wyniki przed wykonaniem, zwłaszcza w doświadczeniach Unicode.
Zachowuj dokładne sekwencje znaków i sekwencje ucieczki:
nie normalizuj automatycznie źródeł Unicode. Rozdział 4
ma historyczną nazwę pliku TeX rozpoczynającą się od 03,
ale jego listingi i katalog Code mają numer 4.

| Rozdział | Przygotowanie przykładu |
| --- | --- |
| 1 | Przykład 1.15 przygotowuje a i b dla prób 1.17, 1.19 i 1.21; 1.29 przygotowuje także import unicodedata dla 1.31 i 1.33. |
| 2 | Uruchamiaj niezależne przykłady kodowania, dekodowania i obsługi wyjątków. |
| 3 | Porównuj jawne warianty BE i LE. W listingu 3.16 kodowania utf-16 i utf-32 bez jawnego porządku bajtów zależą od platformy. |
| 4 | Badaj formatowanie osobnych wartości; nie utożsamiaj formatowania z modyfikacją liczby. |
| 5 | Porównuj bytes i bytearray; obserwuj świadomie wywołane i obsłużone wyjątki. |
| 6 | Przygotuj dane/proba.bin zgodnie z instrukcją poniżej. Uruchom przykład 6.1 z katalogu projektu i z innego katalogu; próby 6.2–6.7 pokazują zależność od środowiska. W 6.9 użyj funkcji z 6.8 i jawnej bezwzględnej bazy. |
| 7 | Samodzielne 7.1, 7.4, 7.5 i 7.7 tworzą i usuwają własne katalogi tymczasowe. Dla zależnych prób 7.3, 7.9, 7.11 i 7.12 przygotuj oddzielny istniejący plik UTF-8 i zmienną path; katalog z 7.1 został już usunięty. W 7.16 przypisz `path` nowy plik wewnątrz osobnego katalogu tymczasowego. Zapis zastąpi istniejącą zawartość. Wykonaj odczyty przed wyjściem z bloku `with`. |
| 8 | Zachowaj text z 8.1 dla 8.3. Pozostałe pliki można badać osobno. |
| 9 | Porównuj 9.1 z 9.2, następnie 9.4–9.11. Dla 9.12 zachowaj import Path z 9.11. |
| 10 | Przykłady 10.1 i 10.6 używają własnych katalogów tymczasowych; funkcje 10.7 i 10.8 wywołuj na kontrolowanych danych. Dopisz 10.10 do kopii 10.9, aby były dostępne definicje i importy. W dzienniku z 10.9 po WARN występuje dwukropek, w 7.10 spacja. |

### Dane do rozdziału 6

W nowym, osobnym katalogu ćwiczeń przygotuj cztery bajty
00 FF 80 2A w pliku dane/proba.bin. Przykładowy sposób (tryb xb
zapobiega nadpisaniu istniejącej próbki):

```python
from pathlib import Path

directory = Path("dane")
directory.mkdir(exist_ok=True)
with (directory / "proba.bin").open("xb") as stream:
    stream.write(bytes.fromhex("00 ff 80 2a"))
```

Skopiuj 6.1-relative_binary_path.py do tego katalogu i uruchom go
z katalogu ćwiczeń, a następnie z innego katalogu roboczego.
Do 6.7 zachowaj położenie skryptu względem podkatalogu dane.
Nie wykonuj prób zapisu na cennych plikach.

## Doświadczenia E01–E18 i U01–U02

Listingi zawierają definicje do doświadczeń. Testy tworzą dane w
katalogach tymczasowych i można je uruchomić z katalogu tomu.

```bash
python3 -m unittest discover -s Code/tests -v
```

Jeżeli jesteś w samym katalogu `Code` albo w katalogu `files`
rozpakowanego archiwum, obok katalogów `1`–`10` i `tests`, użyj
krótszej ścieżki.

```bash
python3 -m unittest discover -s tests -v
```

Oba polecenia uruchamiają ten sam zestaw 61 testów.

| Rozdział | Listing do doświadczeń |
| --- | --- |
| 1 | 1/1.41-etykiety_unicode.py |
| 2 | 2/2.16-kontrakt_tekstu.py |
| 3 | 3/3.20-kodowania_porownawcze.py |
| 4 | 4/4.26-raport_stanowiska.py |
| 5 | 5/5.24-rekord_binarny.py |
| 6 | 6/6.16-baza_pomiarow.py |
| 7 | 7/7.15-kopia_i_tekst.py |
| 8 | 8/8.20-raport_json.py |
| 9 | 9/9.17-przenosne_zasoby.py |
| 10 | 10/10.9-katalog_pomiarow.py |
