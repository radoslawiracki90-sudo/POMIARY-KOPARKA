# Gdzie skończyliśmy

**[TB216 Bok 4.9.27](TB216.md)** • Testowe łączenie wysokości H/X i 3D z rozpoznawaniem kierunku ruchu. Porównać obie strony ruchu przy identycznej geometrii, jednym zerowaniu i niezależnym odniesieniu. Wagi są eksperymentalne.

**[TB216 Bok 4.9.26](TB216.md)** • Raport z testu z postojami, miarką i szacowaniem przechyłu płaszczyzny z grawitacji. Porównanie 3D tylko w raporcie. Test terenowy po jednym zerowaniu przy H 56,5 i zmierzonym X. Nie poziomować koparki specjalnie do testu.

**[TB216 Bok 4.9.25](TB216.md)** • Szybkie połączenie z ostatnim czujnikiem po naciśnięciu Bluetooth, lista WT i korekta 4.9.24. Do sprawdzenia na Androidzie ponowne łączenie i wysokość na postoju. H 56,5 i X 121 bez zmian.

**[TB216 Bok 4.9.24](TB216.md)** • Testowa korekta kąta przy powrocie do poziomu odniesienia z użyciem kierunku grawitacji. Potrzebna próba na TB216 ze stabilnym mocowaniem, przy gruncie i tuż nad nim. Sprawdzić również BLE w tle.

**[TB216 Bok 4.9.23](TB216.md)** • Ekran „Powrót do zera” do zdjęcia telefonem i usługa Android dla BLE w tle. Sprawdzić na tablecie blokadę ekranu i jeden powrót na grunt. Przyczyna powolnego spadku kąta pozostaje do potwierdzenia.

**[TB216 Bok 4.9.22](TB216.md)** • Porównanie IMU z kątem 3D z akcelerometru i zapis CSV w Opcjach. Wysokość bez zmian. Potrzebny zapis pełnego powrotu na ziemię, żeby ustalić źródło stabilizacji.

**[TB216 Bok 4.9.21](TB216.md)** • Diagnostyka zera po przerwie BLE. H 56,5 cm i X 121 cm. Przy nieruchomej łyżce porównać IMU Δ i g Δ tuż po zerowaniu oraz po minucie. Nie stosować do prowadzenia wykopu.

**[TB216 Bok 4.9.20](TB216.md)** • Test na maszynie z USB w prawo. H 56,5 cm, X 121 cm. Wysokość na żywo z modelem na głównym ekranie. Po instalacji sprawdzić wymiary, ustawić zero na ziemi i zweryfikować wysokość niezależnie.

**[TB216 Bok 4.9.19](TB216.md)** • Boczne mocowanie przez przeliczenie orientacji WIT. Przywrócono zerowanie i wskazania Biurka z 4.9.16. Pozostaje próba fizyczna powrotu do poziomu.

**[TB216 Bok 4.9.18](TB216.md)** • Poprawiono komunikat po zerowaniu i przywrócono podgląd podczas ruchu w Biurku. Test BLE w symulacji przeszedł. Następny krok to sprawdzenie na tablecie i rzeczywistej poziomicy.

**[TB216 Bok 4.9.17](TB216.md)** • W Biurku i H/X obowiązuje montaż boczny. Testy na symulowanych ramkach BLE przeszły. Pozostaje sprawdzić znak, powrót do zera i wysokość na rzeczywistym czujniku. Zachowano 4.9.16.

**Najbliższy krok • [HDD](HDD.md)**
Właściciel ma Mag 9 i sondę Echo 50. Podał 12 kHz. Szukamy gotowego odbiornika USB w jednej obudowie, bez lutowania, do 500 zł na próbę. Przed zakupem potwierdzić czułość przy 12 kHz, dostęp do surowych próbek i koszt całego toru. Najpierw test w powietrzu. Zasięg 3 m pozostaje celem do sprawdzenia.

**[Koparka](TB216.md) i [testy](PROBY.md)**
TB216 3D 4.9.16 jest punktem odniesienia. Użytkownik potwierdził działanie na tablecie w poziomie z jednym czujnikiem BLE. Dokładność na maszynie wymaga pomiarów. RTK jest symulowane. Szukamy odbiornika dwuantenowego do 1500 zł z antenami przy koniku.

**[Kamery 3D](KAMERY.md)**
Etap koncepcji widoku wokół pojazdu. Do prób dostępny jest komputer z RTX 3060.

**Ostatnia zmiana**
Dodano instrukcję zapisu postępów w GitHub. Aplikacja bez zmian. W sesji tworzenia instrukcji GitHub działał, PyPI zwróciło HTTP 200, a pośrednik dwukrotnie odmówił połączenia z HobbyDrone (CONNECT 403). Kolejna sesja powinna sprawdzić dostęp ponownie.
