# POMIARY-KOPARKA • od tego zacznij

[**Aktualny stan i następny krok**](dokumentacja/STAN.md) • [Instrukcje dla Codex](AGENTS.md)

Trzy powiązane tematy z jednej rozmowy. Wersją odniesienia koparki jest **TB216 3D 4.9.16**. To opracowanie przebiegu rozmowy i plików, bez pełnego stenogramu i wszystkich zdjęć z czatu.

| Temat | Stan | Gdzie zajrzeć |
|---|---|---|
| HDD | Mag 9 i Echo 50 są u właściciela. Szuka odbiornika do prób za maks. 500 zł, najlepiej w jednej obudowie. | [HDD i ocena ofert](dokumentacja/HDD.md) |
| Koparka | Działająca aplikacja na tablet, jeden czujnik, symulowane RTK. Budżet GNSS do 1500 zł. | [TB216 i GNSS](dokumentacja/TB216.md) • [Historia testów](dokumentacja/PROBY.md) |
| Kamery | Koncepcja widoku 360° i obracania widoku wokół pojazdu. Komputer z RTX 3060. | [Kamery 3D](dokumentacja/KAMERY.md) |

## Jak kontynuować

Rozmawiamy po polsku, praktycznie i bez zbędnego żargonu. Właściciel lubi kolorowe schematy, konkretne przykłady, gotowe pliki i ceny w złotych. Gdy prosi tylko o wyjaśnienie, nie zmieniać aplikacji. Budżety projektów są oddzielne. Wyraźnie rozróżniać oferty sprawdzone, dane ze zrzutów i szacunki.

W nowej rozmowie można napisać „Przeczytaj README.md i dokumentację z repozytorium. Wracamy do HDD. Znajdź odbiornik USB do testu Echo 50, bez lutowania, do 500 zł. Najpierw potwierdź użyteczne pasmo przy 12 kHz i dostęp do surowych próbek”.

## Pliki w repozytorium

- [Pobierz instalator TB216 3D 4.9.16](wydania/TB216-3D-4.9.16.apk?raw=1). Instalator podpisano kluczem testowym. W repozytorium nie ma prywatnego klucza ani zestawu narzędzi Android SDK.
- [Panel HTML](panel/TB216-BLE-4.9.16.html) oraz [źródła na tablet](tablet/) to bieżąca wersja. W starszym środowisku katalog app/ zawierał odrębny wcześniejszy prototyp.
- [Pierwotne założenia](dokumentacja/TB216-pierwotne-zalozenia.txt) są historycznym materiałem użytkownika. Późniejsze decyzje są w dokumentacji. [CSV](dokumentacja/pomiary/) pochodzą z wcześniejszych eksperymentów.
- W poprzednim czacie dostęp do witryn był ograniczony mimo zmian ustawień. W nowym sprawdzić dostęp na bieżąco. Pracę w nowym czacie zacząć od aktualnej gałęzi main tego repozytorium.
