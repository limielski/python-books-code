# Kod przykładów — tom 13 „Napisy, bajty i ścieżki”

Katalogi `1/`–`10/` zawierają 97 numerowanych plików Python.
Nazwa `<rozdział>.<listing>-<nazwa>.py` wskazuje numer listingu;
luki odpowiadają fragmentom inline. Czternaście samodzielnych
programów ma automatycznie generowany wynik. Zachowano wszystkie
osobno numerowane wyniki i przykłady zależne od wcześniejszych
definicji. Kodowania zależne od rodzimej kolejności bajtów,
ścieżki zależne od katalogu roboczego i systemu operacyjnego
oraz przykłady wymagające plików wejściowych nie otrzymują
automatycznego wyniku zależnego od komputera autora.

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
| 7 | Samodzielne 7.1, 7.4, 7.5 i 7.7 tworzą i usuwają własne katalogi tymczasowe. Dla zależnych prób 7.3, 7.9, 7.11 i 7.12 przygotuj oddzielny istniejący plik UTF-8 i zmienną path; katalog z 7.1 został już usunięty. |
| 8 | Zachowaj text z 8.1 dla 8.3. Pozostałe pliki można badać osobno. |
| 9 | Porównuj 9.1 z 9.2, następnie 9.4–9.11. Dla 9.12 zachowaj import Path z 9.11. |
| 10 | Przykłady 10.1 i 10.6 używają własnych katalogów tymczasowych; funkcje 10.7 i 10.8 wywołuj na kontrolowanych danych. |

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
