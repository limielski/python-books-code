# Kod przykładów — tom 15 „Deskryptory, settery, gettery”

Numer w nazwie źródła odpowiada numerowi widocznego listingu.
Luki odpowiadają fragmentom inline. Samodzielne pliki uruchamiaj
w osobnych procesach, a przykłady zależne składaj na kopii zgodnie z tekstem.

- Rozdziały 1 i 2: samodzielne przykłady metod, getterów, setterów i property.
- Rozdział 3: połącz 3.2 z 3.3; 3.6 pokazuje odrębny wariant.
  Dla próby 3.7 użyj definicji 3.8, a operacje odrzucane badaj osobno.
- Rozdział 4: próby 4.7–4.15 korzystają z Panel z 4.6.
  Dla 4.19–4.20 użyj NonNegative z 3.6, dla 4.26 i 4.28 z 4.25.
  Próby 4.22 i 4.31 wymagają odpowiednio rozwiązań 4.23 i 4.32.
  Do 4.38 i 4.40 dołącz TypedField z 4.37; dla próby 4.39 użyj 4.40.
  Niektóre listingi kończą się błędem zgodnie z opisem ćwiczenia.
- Rozdział 5: przykłady syntezy, w tym pamięć podręczna i jej unieważnianie.
- Rozdział 6: samodzielne studium D01 znajduje się w katalogu 6.
- Rozdział 7: trzy projekty w listingach 7.4–7.6 i kontrpróba 7.8.
  Listing inline V06 wyróżnia przedpremierowe zachowanie CPythona 3.16.

Z katalogu tomu uruchom testy biblioteki standardowej.

    python3 -m unittest discover -s Code/tests -v
