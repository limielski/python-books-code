# Kod towarzyszący tomowi 1

Pliki wykładowe są źródłami listingów LaTeX, a nie technicznymi kopiami
`BookListing`. Nazwy w katalogach 1–9 stosują
numerację LBT: `<rozdział>/<numer-listingu>-<nazwa>.py`.
Numerację po zmianach sprawdza BookCode Normalizer.

- `BookCodeWithGeneratedResult`: wynik wykonania powstaje w LBT.
- `BookCodeFileListing`: kod bez automatycznego wykonywania podczas buildu.
- Pliki `*intentional_syntax_error.py`, `*intentional_name_error.py`
  i `*exercise_undefined_name.py` są celowo błędne. Nie uruchamiać ich
  jako zwykłego zestawu poprawnych programów.
- Pliki ćwiczeń mogą być szkieletami albo zawierać celowo błędną logikę.

Polecenia terminala, przykładowe sesje i teksty przewidywań pozostają
w książce jako `BookListingInline`. Przykłady można uruchamiać bezpośrednio z katalogów `1`–`9`.
Skrypty z katalogów 4 i 5, które odczytują dane przez `input()`,
przyjmują wpis po uruchomieniu. Losowanie bez ustalonego ziarna w
rozdziale 7 jest przykładem do samodzielnego uruchomienia.
Próby z asercjami w rozdziałach 8 i 9 uruchamiaj bez opcji `-O`.

Publiczny eksport kodu wykładu przygotowuje `make code-compile-public-zip`
w środowisku LBT przy aktywnej książce.
