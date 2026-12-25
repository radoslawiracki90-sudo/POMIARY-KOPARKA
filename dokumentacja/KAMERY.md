# Kamery 360° i obracany widok 3D

Pomysł z rozmowy o nowoczesnych samochodach. Operator ma oglądać pojazd z lotu ptaka, oddalać widok i obracać wirtualną kamerę. Rozważano pierwszy test na samochodzie, docelowo zastosowanie przy koparce. To koncepcja. Nie ma potwierdzonego zakupu, zdjęć kalibracyjnych, gotowego programu ani wybranego modelu kamer.

## Co już wiemy
- Dostępny komputer z NVIDIA RTX 3060. Największe zainteresowanie budzi programowe scalanie, późniejsza kalibracja, płynność i opóźnienie.
- Padały pytania o 10 kamer, cenę do 1000 zł za kamerę i gotową centralkę za ok. 16 tys. zł. To rozważane przykłady. Nie ustalono budżetu całego projektu.
- Omawiano maty kalibracyjne, drogę obrazu po kablach i Jetson. Jetson jest komputerem do przetwarzania obrazu. Wejścia i ewentualny deserializator trzeba dobrać do konkretnych kamer i płyty. Przykładowy tor samochodowy to kamera GMSL lub FPD-Link, przewód, zgodny deserializator, wejście CSI, komputer, ekran. Do prób można zacząć od zdjęć.

## Proponowany kolejny eksperyment
1. W nieruchomej scenie z widocznymi znacznikami i znanymi odległościami wykonać zdjęcia z planowanych punktów montażu z przodu, tyłu i boków. Zachować wspólne obszary sąsiednich zdjęć. Dla testu na żywo potrzebna synchronizacja kamer.
2. Wyznaczyć parametry obiektywu i zniekształcenia, potem pozycje kamer względem pojazdu. W OpenCV skorygować obraz, przeliczyć na wspólną płaszczyznę gruntu i połączyć strefy nakładania. Na środku umieścić model pojazdu. Sprawdzić linie i odległości na łączeniach.
3. Osobno ocenić wirtualną kamerę 3D. Obraz rzutowany na grunt zniekształca wysokie obiekty. Realistyczne zmiany perspektywy wymagają informacji o geometrii sceny. Obszary zasłonięte trzeba oznaczyć. Wcześniejszy obraz nie potwierdza aktualnej sytuacji za przeszkodą.
4. Zmierzyć opóźnienie od kamery do ekranu, rozdzielczość, płynność i zachowanie w słońcu. Na koparce dodatkowo uwzględnić obrót nadwozia względem gąsienic oraz ruch wysięgnika. Widok eksperymentalny nie zastępuje kontroli martwych pól.

Przy następnym omawianiu sprzętu właściciel preferuje kolorowy rysunek połączeń z podpisami po polsku.
