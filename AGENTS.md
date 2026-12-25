# Kontynuacja projektu
Na początku pracy przeczytaj README.md i właściwe notatki w dokumentacja/ (TB216.md i PROBY.md, KAMERY.md lub HDD.md). Jeśli rozmowa obejmuje kilka tematów, sprawdź każdy z nich. Pisz po polsku, o ile użytkownik nie wybierze inaczej.
Odróżniaj działającą wersję od prototypów i planów. Przy zmianach zachowaj dostęp do wersji odniesienia TB216 4.9.16. Po istotnych zmianach uaktualnij stan i następne kroki w dokumentacji. Nie zapisuj kluczy podpisu, haseł ani tokenów w Git.

## Na początku nowej rozmowy

1. Sprawdź stan lokalny i aktualność względem GitHub (git fetch origin main). Jeśli lokalna kopia jest starsza, przeczytaj aktualny dokument z git show origin/main:dokumentacja/STAN.md. Zachowaj lokalne zmiany. Przeczytaj też [stan projektu](dokumentacja/STAN.md) i wskazane wyżej notatki.
2. Jeśli użytkownik dopuszcza dostęp do sieci, raz w nowej sesji sprawdź publiczną stronę produktu i stronę kontrolną. Podaj krótko wyniki. Błąd CONNECT dotyczy połączenia przez pośrednika. Sam kod 200 nie potwierdza treści oferty. Przy braku dostępu kontynuuj pracę lokalną.

```sh
curl -sSL --max-time 12 -o /dev/null -w 'HobbyDrone %{http_code}\n' 'https://www.hobbydrone.cz/pl/gps-module-holybro-h-rtk-mosaic-g5--dual-antenna-heading-/'
curl -sSL --max-time 12 -o /dev/null -w 'PyPI %{http_code}\n' https://pypi.org/
```

## Zapis postępów na życzenie właściciela

Po istotnej zmianie, próbie lub decyzji, przed zakończeniem pracy, zaktualizuj dokumentacja/STAN.md i odpowiednią notatkę. Zapisz wynik testu, ograniczenia i następny krok. Pomijaj zwykłe pytania, sam test sieci oraz zadania z poleceniem bez zmian lub bez publikacji.

- Sprawdź, czy origin prowadzi do radoslawiracki90-sudo/POMIARY-KOPARKA. Dodaj do indeksu wyłącznie własne pliki projektu i przejrzyj różnice. Zachowaj cudze zmiany poza swoim commitem.
- Odśwież SHA256SUMS.txt dla zawartości indeksu poza samym manifestem. W czystej kopii po dodaniu zmian można użyć `git ls-files -z -- ':!SHA256SUMS.txt' | xargs -0 sha256sum > SHA256SUMS.txt`. Sprawdź sumy i dodaj manifest.
- Po testach wykonaj commit i wyślij na main przez `git push origin HEAD:refs/heads/main`, jeśli historia obejmuje aktualny main i tylko zamierzone zmiany. Nigdy nie wymuszaj wysyłki. Przy rozbieżności uwzględnij równoległą pracę i ponów testy.
- Potwierdź hash przez `git ls-remote origin refs/heads/main`. Podaj link do commita lub jasno opisz, co pozostało lokalnie i dlaczego.
