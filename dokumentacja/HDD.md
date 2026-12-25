# HDD • własny lokalizator ręczny

## Punkt wyjścia
Właściciel ma lokalizator Underground Magnetics Mag 9 i odblokowaną sondę Echo 50. Wskazał „12” w odpowiedzi na pytanie o kHz. Potwierdzić dokładną częstotliwość na ekranie Mag 9, tryb, oznaczenie i dokumentację sondy. Znaczenie odblokowania pozostaje nieustalone.

Typowa głębokość przewiertu wynosi 3 m. Operator chodzi z odbiornikiem po powierzchni nad przewiertem. Docelowo chciałby widzieć położenie, głębokość, pochylenie, obrót zegarowy, temperaturę i baterię na tablecie. Pierwotnie rozważaliśmy własny nadajnik z IMU, sterownikiem i cewką ferrytową. Zakup nadajnika odkładamy, bo jest Echo 50. Rozważane alternatywy obejmowały fale sejsmiczne i nawigację inercyjną. Wybrany kierunek prób to odbiór zmiennego pola magnetycznego istniejącej sondy.

## Najbliższy zakup i warunki
Budżet na eksperyment 500 zł łącznie. Brak lutownicy i multimetru, można pożyczyć. Preferencja to jedna obudowa z anteną, wzmacniaczem, przetwornikiem i USB. Najpierw komputer, później ewentualnie Bluetooth z odbiornika do tabletu. Nie ustalono gotowego modelu spełniającego wymagania.

1. Wymagać udokumentowanego pasma pomiarowego wokół częstotliwości sondy, czułości i poziomu szumu w tym paśmie. Sama częstotliwość wyjściowa lub próbkowania czujnika nie wystarcza.
2. USB musi udostępniać próbki przebiegu, np. PCM lub udokumentowane API. Potrzebne stałe wzmocnienie i możliwość wyłączenia AGC, redukcji szumu i korekcji mowy. Przy 12 kHz sensowne są 48 lub 96 kS/s z właściwym filtrem wejściowym. Sprawdzić również szerokość pasma modulacji.
3. Jeżeli brak kompletu, rozważyć gotową antenę odbiorczą VLF ze wzmacniaczem i osobny interfejs USB z wejściem liniowym. Sprawdzić poziomy, złącza, zasilanie i koszty. Nie obiecywać zasięgu 3 m bez pomiarów.
4. Zdjęcie z Fruugo przedstawiało pętlę H-FIELD EMC/EMI 10 kHz–200 MHz za 299 zł + 58,49 zł. Brak potwierdzenia USB i czułości przy 12 kHz. Druga oferta FLCH101 fluxgate/gradiometr za 187,99 zł. Nie potwierdzono pasma ani interfejsu. Obie ceny pochodzą ze zrzutów. Ostatni wątek dotyczył uzyskania charakterystyki częstotliwościowej, czułości i rodzaju wyjścia FLCH101. Żadnego zakupu nie potwierdzono.

## Plan doświadczenia
Najpierw jeden kanał. Porównać widmo przy wyłączonej i włączonej sondzie. Na otwartym terenie ustalić orientację, wzmocnienie i odległość od środka sondy. Zapisać próbki dla 0,5, 1, 2 i 3 m, a przy dobrym sygnale także 5 i 10 m. Unikać przesterowania. Porównać z miarką i Mag 9. Powtórzyć dla różnych ustawień, potem w obudowie głowicy i gruncie. Pomysł aplikacji „HDD – Echo Analyzer” obejmuje wykres, widmo, częstotliwość, stosunek sygnału do szumu, historię i eksport. Kod jeszcze nie powstał.

Trzy wzajemnie prostopadłe cewki mierzą trzy składowe pola. Dwa takie zestawy np. 50 cm nad sobą pozwoliłyby ocenić zmianę pola z wysokością. Dla idealnego dipola poziomego dokładnie pod spodem stosunek amplitud przy 3 i 3,5 m to około 1,59. To przykład teoretyczny. Potrzebne są kalibracja kanałów, synchronizacja, geometria pola, uwzględnienie metalu, pochylenia i zakłóceń. Samo wykrycie nośnej nie daje głębokości ani danych cyfrowych. Dostępność telemetrii sprawdzić w oficjalnym protokole lub interfejsie producenta. Prototyp tylko do porównań z wiarygodnym sprzętem, bez prowadzenia przewiertu na jego podstawie.
