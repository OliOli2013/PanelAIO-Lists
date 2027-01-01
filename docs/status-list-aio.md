# AIO Team: status list kanałów

Listy AIO Team: codziennie o 00:00 czasu polskiego publikujemy najnowsze potwierdzone zmiany satelitarne.

## Kontrola nocna 02.01.2027 (cykl 00:00 czasu polskiego)

Wydano wszystkie trzy warianty po noworocznych zmianach potwierdzonych w aktualnych raportach SatIndex i KingOfSat oraz referencjach z Vhannibal Motor i JakiTaki z 01.01.2027. Zachowano istniejący układ i pliki IPTV, kamer, radia internetowego i sekcji wyłączonych z automatyzacji. Nie wykonywano pomiarów na tunerze.

| Wariant | Wydanie | Ostatnia zmiana SAT | Wynik |
| --- | --- | --- | --- |
| 13E IPTV | 2027-01-02 | 02.01.2027 | Hot Bird: migracje, nowe kanały, wyłączenia |
| 13E 19.2E IPTV | 2027-01-02 | 02.01.2027 | Hot Bird oraz Astra: nowe nazwy, wyłączenia |
| 13E 19.2E 16E 23E IPTV | 2027-01-02 | 02.01.2027 | Hot Bird oraz Astra; 16°E i 23,5°E bez potwierdzonych zmian |

### Hot Bird 13°E (wszystkie trzy listy)
- Eleven Extra: istniejący test17011, SID 17011, 10 758 V, nazwany zgodnie z emisją; jedna referencja w odpowiednich bukietach. Dodano do Sport i CANAL+, w CANAL+ oraz Polsat Box umieszczono za Eleven Sports 1 4K (pozycja 183 CANAL+; komunikat Polsat Box 225/325/825). Nie powielano trzech pozycji operatora. Nie potwierdzono nowej pełnej kolejności Orange TV SAT.
- Eleven Sports 1–4: stare SID 15721–15724 z 10 796 V zastąpiono działającymi 1803, 1804, 1808, 1809 z 11 117 V; usunięto tylko wynikające z migracji martwe duplikaty. Eleven Sports 1 4K bez zmian.
- CANAL+ 1 HD: zakończone kopie 15701 i 15751 na 10 796 V; zachowano właściwy SID 4402 na 10 719 V, w Uzupełnieniach zmieniono referencję. Mezzo: stary SID 16939 z 10 930 H zastąpiono 14240 na 11 411 H lub usunięto stary duplikat. Mezzo Live HD i CANAL+ 4K Ultra HD bez zmian.
- Dodano AL24 NEWS HD (FTA), 11 034 V, SID 1710, TSID 12600, ONID 318, typ referencji 1 potwierdzony w świeżych listach; w obu bazach i bukietach FTA 13E i Informacyjne.
- Usunięto zakończone emisje 10 796 V: HOME TV 15733, Music Gold 15734, Music TV 15735, POWER TV 15736, StudioMed TV 15726. Pozostawiono transponder i odrębną usługę radiową 15790, brak dowodu jej wyłączenia. Usunięto również CNBC HD 4902 (11 179 H), Al Jazeera Live 706 (12 111 V), Brazzers TV 16940 (10 930 H), zachowując inne odrębne usługi, w tym Al Jazeera Live HD 1603.
- Na 12 466 V SID 4204 zmieniono oznaczenie Sky Cinema Christmas HD na Rocky Collection, bez zmiany referencji. Zmiana dotyczy zwykłego DVB, nie Sky DE iCam.

### Astra 19,2°E (dwa warianty)
- 11 053 H: tagesschau24 HD / ONE HD / ARD alpha HD zastąpione na tych samych SID 10375/10376/10377 przez DMF 3 HD / DMF 1 HD / TELEGOLD HD. Typ 25 oraz parametry bez zmian; dostawca SES potwierdzony w świeżych listach. DMF 3 HD przeniesiono z Informacyjnych do Filmowych; pozostałe emisje SD niezależne.
- Nazwy INFO HD, neo HD oraz BR KLASSIK zaktualizowano zgodnie z referencjami ze skanu 01.01; bez zmiany identyfikatorów.
- Usunięto TV1 OOE NEU (SID 13315, 11 273 H), nie austriacką odrębną usługę. Usunięto pięć zakończonych radiowych emisji DVB na 11 053 H: Die Maus, NDR Blue, NDR Info Spezial, NDR Schlager i WDR Event. Radio internetowe bez zmian.
- Nie usuwano całego 12 634 H ani 12 604 H: aktualne obserwacje nie potwierdzają wszystkich wyłączeń. Volksmusik.TV: raport programu zastępczego, ale aktualna etykieta w Vhannibal nadal stara; zachowano klucz, również DMF/TELEGOLD SD do potwierdzenia etykiety, obie kopie CNN i sonnenklar.TV SD. DOKUSAT 2SD z 01.01 pozostaje bez zmian.

### Kontrola techniczna i źródła
Odczytano świeże Vhannibal Motor z 01.01.2027 (archiwum z 17:16), JakiTaki 01.01 oraz aktualne wykazy SatIndex/KingOfSat. LyngSat niedostępny; daty poszczególnych raportów różnią się. Pełne wykazy dekoderów Polsat Box i CANAL+ nie miały nowej potwierdzonej kompletnej numeracji; zastosowano jedynie udokumentowaną pozycję Eleven Extra względem Eleven Sports 1 4K. Nie wykonano hurtowego sortowania. Sprawdzono skład obu baz, zachowanie wszystkich niezmienianych rekordów, brak nowych osieroconych zwykłych referencji i duplikatów, CRC i kolejność plików ZIP, changelogi oraz bajtową zgodność niezmienianych bukietów. Nie gwarantuje to EPG/piconów, jeżeli nadawca lub odbiornik ich nie dostarcza.

Źródła: [SatIndex, zmiany 01.01](https://www.satindex.de/update.php), [KingOfSat 13°E](https://en.kingofsat.net/news13E), [19,2°E](https://en.kingofsat.net/news19.2E), [16°E](https://en.kingofsat.net/news16E), [23,5°E](https://en.kingofsat.net/news23.5E), [AL24 NEWS HD](https://www.satindex.de/channel/40967/), [Eleven Extra](https://www.satindex.de/channel/40972/), [11 053 H](https://www.satindex.de/frequenz/11053/), [Vhannibal Motor](https://www.vhannibal.net/), [JakiTaki 01.01](https://github.com/OliOli2013/PanelAIO-Lists/blob/26d3f0fd2709b270296a1bcb3c8ade9b28a50cc1/archives/jakitaki_2x1_2027-01-01.zip), [Spaceman TV Portal](https://www.spaceman-tvportal.de/index.php), [CANAL+ zmiany numeracji](https://satkurier.pl/news/254427/canal-przestawia-kanaly-od-1-grudnia-miejsce-pod-eleven-extra.html), [pozycje Eleven Extra](https://icyfrowypolsat.pl/eleven-extra-gdzie-ogladac-lista-operatorow-pakiety-i-ceny/), [Polsat Box](https://sklep.polsatbox.pl/noweepg), [Orange TV SAT](https://nasz.orange.pl/t5/Telewizja/Lista-kana%C5%82%C3%B3w-Orange-telewizja-satelitarna/td-p/135605).

## Kontrola nocna 01.01.2027 (cykl 00:00 czasu polskiego)

Wydanie dwóch wariantów z Astrą 19,2°E: na 11 244 H zmieniono nadawaną nazwę LILO.TV na DOKUSAT 2SD. SatIndex i Spaceman TV Portal potwierdzają nową identyfikację 31.12.2026. SID 13222, TSID 1003, ONID 1, parametry i dotychczasowe referencje pozostają bez zmian. Zmieniono tylko nazwę w obu bazach i dwa istniejące opisy (FTA Astra oraz HD+ Deutschland) w każdym ZIP-ie. Nie oznacza to potwierdzenia docelowej ramówki: niezależny raport wskazuje nadal telezakupy i dotychczasowe EPG. Inne emisje DOKUSAT pozostawiono.

| Wariant | Wydanie | Ostatnia zmiana SAT | Wynik |
| --- | --- | --- | --- |
| 13E IPTV | 2026-12-29 | 29.12.2026 | Bez nowych w pełni potwierdzonych referencji w dostępnych danych |
| 13E 19.2E IPTV | 2027-01-01 | 01.01.2027 | Zmiana nazwy LILO.TV → DOKUSAT 2SD |
| 13E 19.2E 16E 23E IPTV | 2027-01-01 | 01.01.2027 | Zmiana nazwy LILO.TV → DOKUSAT 2SD |

- **13°E:** AL24 NEWS HD na 11 034 V (SID 1710) potwierdzony w dwóch źródłach, ale brak odczytu typu usługi DVB; nie dodano na podstawie samej rozdzielczości obrazu. Na 10 758 V w wykazie z 31.12 nadal test17011, pomimo EPG Eleven Extra. Ostatnie dostępne dane dla 10 796 V z 31.12 nadal zawierają stare emisje Eleven Sports, CANAL+ 1 HD i MWE. Nie potwierdzono ich rzeczywistego wyłączenia po północy.
- **19,2°E:** SatIndex 31.12 wskazuje nadal sygnał 12 634 H (13 dB, 14 usług), mimo wcześniejszego raportu KingOfSat. Brak świeżego potwierdzenia wyłączenia po północy; pozostawiono transponder i poszczególne usługi, stare CNN, pozostałe zmiany noworoczne do potwierdzenia. Nie zmieniano parametrów na podstawie zapowiedzi.
- **16°E / 23,5°E:** brak nowych potwierdzonych zmian w dostępnych wykazach. Vhannibal Motor nadal 29.12; LyngSat niedostępny, wykazy mają nierówną aktualność. Nie wykonywano pomiarów na odbiorniku.
- CANAL+ i Orange TV SAT: brak nowego potwierdzonego układu dekoderów; pozycje Eleven Extra w Polsat Box (225/325/825) podano w komunikacie o starcie, brak aktualnego potwierdzenia DVB, nie dodano aplikacji IPTV ani duplikatów. Zachowano pozostałe pliki bukietów bajtowo, w tym IPTV, kamery, radio i sekcje wyłączone z automatyzacji. Walidator wszystkich ZIP-ów oraz 4 testy lokalne zakończyły się poprawnie.

Źródła: [SatIndex: 11 244 H](https://www.satindex.de/frequenz/11244/), [SatIndex: zmiany](https://www.satindex.de/update.php), [Spaceman TV Portal, 31.12](https://spaceman-tvportal.de/), [11 034 V](https://www.satindex.de/frequenz/11034/), [10 796 V](https://www.satindex.de/frequenz/10796/), [10 758 V](https://www.satindex.de/frequenz/10758/), [12 634 H](https://www.satindex.de/frequenz/12633/), [KingOfSat 13°E](https://en.kingofsat.net/news13E), [19,2°E](https://en.kingofsat.net/news19.2E), [16°E](https://en.kingofsat.net/news16E), [23,5°E](https://en.kingofsat.net/news23.5E), [Vhannibal](https://www.vhannibal.net/), [Polsat Box](https://sklep.polsatbox.pl/noweepg), [pozycje Eleven Extra](https://tvpolsat.info/news/76403/eleven-extra-dolacza-do-polsat-box-i-polsat-box-go/), [CANAL+](https://media.pl.canalplus.com/), [Orange TV SAT](https://nasz.orange.pl/t5/Telewizja/Lista-kana%C5%82%C3%B3w-Orange-telewizja-satelitarna/td-p/135605).

## Kontrola nocna 31.12.2026 (cykl 00:00 czasu polskiego)

W dostępnych aktualizacjach do 30.12 nie uzyskano pełnego potwierdzenia nowych referencji wymagających wydania archiwów ZIP. Wszystkie trzy listy zachowują wydanie z 29.12.2026. Potwierdzono sumy SHA-256 wszystkich trzech ZIP-ów względem tego wydania. Najnowszy pobrany skan Vhannibal Motor pochodzi z 29.12; LyngSat niedostępny, część wykazów ma wcześniejsze daty. Nie wykonywano pomiarów na odbiorniku.

| Wariant | Wydanie | Ostatnia zmiana SAT | Wynik |
| --- | --- | --- | --- |
| 13E IPTV | 2026-12-29 | 29.12.2026 | Bez nowych w pełni potwierdzonych referencji |
| 13E 19.2E IPTV | 2026-12-29 | 29.12.2026 | Bez nowych w pełni potwierdzonych referencji |
| 13E 19.2E 16E 23E IPTV | 2026-12-29 | 29.12.2026 | Bez nowych w pełni potwierdzonych referencji |

- **13°E:** KingOfSat 30.12 zgłosił uruchomienie niekodowanej stacji AL24 News International (AL24 NEWS HD), 11 034 V, SID 1710. Automatyczny skan SatIndex zgłosił możliwą emisję o tej samej częstotliwości. Nie ma jeszcze aktualnego odczytu typu usługi DVB; skan Vhannibal 29.12 i trzy obecne bazy nie zawierają tego SID-u na tym transponderze. Dodanie pozostaje do weryfikacji poprawnej referencji, bez zgadywania. Tymczasowego przekazu 12 706 H nie dodano. Na 10 796 V nadal figurują poprzednie emisje; na 10 758 V wykaz z 29.12 nadal pokazuje test17011. Nie wyprzedzano zmian Eleven Extra, Eleven Sports, CANAL+ 1 HD i kanałów MWE. CANAL+ 4K Ultra HD na 11 278 V: dotychczasowe trzy warianty bez zmian.
- **19,2°E:** dokładny wykaz SatIndex 12 634 H ma datę sygnału 30.12 (13 dB, 14 usług), nowszą niż zgłoszenie wyłączenia KingOfSat z 28.12. TELEGOLD zapowiada wyłączenie 31.12; brak potwierdzenia poszczególnych zakończonych emisji. Nie usuwano całego transpondera ani nie powielano istniejącej emisji Shop LC HD. Na 12 604 H ostatnia dostępna data sygnału to 29.12. Pozostałe zmiany noworoczne do potwierdzenia po faktycznym wejściu w życie.
- **16°E i 23,5°E:** dostępne wykazy nie wskazują nowych potwierdzonych zmian; wariant z czterema satelitami pozostaje bez zmian.
- Porównano dostępny PDF Polsat Box z 01.12, aktualności CANAL+ oraz wykaz Orange TV SAT. Nie znaleziono nowej obowiązującej kolejności satelitarnych dekoderów. Nowe informacje o Eleven Extra dotyczą startu 01.01 i nie potwierdzają jeszcze numerów pozycji satelitarnych Polsat Box. Zachowano IPTV, kamery, radio oraz bukiety wyłączone z automatycznej aktualizacji.

Źródła: [SatIndex](https://www.satindex.de/update.php), [11 034 V](https://www.satindex.de/frequenz/11034/), [10 796 V](https://www.satindex.de/frequenz/10796/), [10 758 V](https://www.satindex.de/frequenz/10758/), [12 634 H](https://www.satindex.de/frequenz/12633/), [12 604 H](https://www.satindex.de/frequenz/12604/), [KingOfSat 13°E](https://en.kingofsat.net/news13E), [19,2°E](https://en.kingofsat.net/news19.2E), [16°E](https://en.kingofsat.net/news16E), [23,5°E](https://en.kingofsat.net/news23.5E), [usunięcia](https://en.kingofsat.info/removed.php), [Vhannibal Motor](https://www.vhannibal.net/), [TELEGOLD](https://www.telegold.de/umschalten/), [Polsat Box, PDF 01.12](https://api.plus.pl/file/regulations_lp/cp/noweepg/30-11-2026/uk%C5%82ad_kana%C5%82%C3%B3w_telewizja_satelitarna_polsat_box_01.12.2026.pdf), [CANAL+](https://media.pl.canalplus.com/), [Orange TV SAT](https://nasz.orange.pl/t5/Telewizja/Lista-kana%C5%82%C3%B3w-Orange-telewizja-satelitarna/td-p/135605).

## Kontrola nocna 30.12.2026 (cykl 00:00 czasu polskiego)

W dostępnych aktualizacjach do 29.12 nie potwierdzono nowych zmian wymagających wydania archiwów ZIP. Wszystkie trzy listy zachowują wydanie z 29.12.2026. Potwierdzono identyczne identyfikatory Git trzech ZIP-ów względem zweryfikowanego wydania 29.12; nowe pliki wspólnej bazy nie zmieniły tych archiwów. Kontrola ograniczona dostępnością i aktualnością źródeł: LyngSat niedostępny, najnowszy wykaz Vhannibal Motor z 28.12, nierównomierna aktualność wykazów KingOfSat. Nie wykonywano pomiarów na odbiorniku.

| Wariant | Wydanie | Ostatnia zmiana SAT | Wynik |
| --- | --- | --- | --- |
| 13E IPTV | 2026-12-29 | 29.12.2026 | Bez nowych potwierdzonych zmian w dostępnych danych |
| 13E 19.2E IPTV | 2026-12-29 | 29.12.2026 | Bez nowych potwierdzonych zmian w dostępnych danych |
| 13E 19.2E 16E 23E IPTV | 2026-12-29 | 29.12.2026 | Bez nowych potwierdzonych zmian w dostępnych danych |

- **13°E:** SatIndex 29.12 zgłosił tymczasowy przekaz na 11 058 H, którego nie dodano. PRIMASET 149 wrócił do rozdzielczości SD 28.12; nie potwierdzono zmiany typu DVB ani identyfikatorów. W wykazie 10 796 V nadal figurują poprzednie emisje Eleven Sports i CANAL+ 1 HD oraz stacje MWE. Zapowiedzianych zmian noworocznych nie wdrażano przed ich potwierdzeniem.
- **19,2°E:** Die Neue Zeit TV zmienił rozdzielczość na SD 29.12; brak potwierdzonej zmiany identyfikatorów DVB. KingOfSat nadal wskazuje wyłączenie 12 634 H z 28.12, podczas gdy odczyty SatIndex wskazywały odbiór po tej dacie (w tym odczyt 29.12 godz. 14:26, 13 dB; obecnie dostępna wersja strony pokazuje 28.12 godz. 20:01). Nie potwierdzono trwałego wyłączenia poszczególnych usług. Nadawca TELEGOLD zapowiada wyłączenie starej częstotliwości 31.12, a start dodatkowego TELEGOLD HD na 11 053 H, SID 10377, od 01.01. Nie usuwano całego transpondera; odrębna częstotliwość 12 604 H również wymaga potwierdzenia zmian.
- **16°E i 23,5°E:** w dostępnych aktualizacjach nie znaleziono nowych potwierdzonych zmian do wdrożenia. KingOfSat 28.12 potwierdził wycofanie 4! Story TV SID 21170, którego nie było już w zweryfikowanym wydaniu. Zachowano odrębną usługę Story 4 SID 21169.
- Polsat Box: dostępny PDF z 01.12.2026; CANAL+: komunikaty operatora i wcześniejsze zmiany numeracji; Orange TV SAT: wykaz z 01.10.2024. Nie potwierdzono nowszego obowiązującego porządku dekoderów satelitarnych. Nie zmieniano manifestu, IPTV, kamer, radia ani bukietów wyłączonych z automatycznej aktualizacji.

Źródła: [SatIndex](https://www.satindex.de/update.php), [10 796 V](https://www.satindex.de/frequenz/10796/), [12 634 H](https://www.satindex.de/frequenz/12633/), [12 604 H](https://www.satindex.de/frequenz/12604/), [KingOfSat: zmiany](https://en.kingofsat.net/new.php), [usunięcia](https://en.kingofsat.info/removed.php), [23,5°E](https://en.kingofsat.net/news23.5E), [Vhannibal](https://www.vhannibal.net/), [TELEGOLD: zmiana częstotliwości](https://www.telegold.de/umschalten/), [TELEGOLD HD](https://www.telegold.de/telegold-hd/), [Polsat Box, PDF 01.12](https://api.plus.pl/file/regulations_lp/cp/noweepg/30-11-2026/uk%C5%82ad_kana%C5%82%C3%B3w_telewizja_satelitarna_polsat_box_01.12.2026.pdf), [CANAL+](https://media.pl.canalplus.com/), [Orange TV SAT](https://nasz.orange.pl/t5/Telewizja/Lista-kana%C5%82%C3%B3w-Orange-telewizja-satelitarna/td-p/135605).

## Kontrola nocna 29.12.2026 (cykl 00:00 czasu polskiego)

Wydanie SAT dla wszystkich trzech wariantów. Usunięto nieaktualny duplikat CANAL+ Seriale HD z 10 796 V (SID 15753) w bukiecie AIO - Uzupełnienia SAT oraz odpowiadający mu rekord w obu formatach bazy. SatIndex i KingOfSat potwierdzają zakończenie tej emisji 28–29.11.2026; aktualna emisja 11 278 V (SID 13008, TSID 400, ONID 318) pozostaje na swoim miejscu.

| Wariant | Wydanie | Ostatnia zmiana SAT | Wynik |
| --- | --- | --- | --- |
| 13E IPTV | 2026-12-29 | 29.12.2026 | Usunięto nieaktualny duplikat |
| 13E 19.2E IPTV | 2026-12-29 | 29.12.2026 | Usunięto nieaktualny duplikat |
| 13E 19.2E 16E 23E IPTV | 2026-12-29 | 29.12.2026 | Usunięto nieaktualny duplikat |

- **13°E:** bieżący wykaz KingOfSat potwierdza CANAL+ Seriale HD na 11 278 V. W archiwum Vhannibal Motor z 28.12 pozostał również stary rekord, mimo wcześniejszego potwierdzenia zakończenia emisji przez oba źródła. Nie importowano tego duplikatu. Pozostawiono pozostałe emisje 10 796 V: nie ma potwierdzenia wcześniejszego wyłączenia Eleven Sports, CANAL+ 1 HD ani kanałów MWE. Nowy przekaz 11 187 V to tymczasowy feed.
- **19,2°E:** KingOfSat (28.12) zgłosił wyłączenie 12 634 H, lecz dokładna strona SatIndex wskazuje odbiór 28.12 o 20:01, a wcześniejszy odczyt wskazywał 27.12. Źródła są rozbieżne. Nie usuwano transpondera ani usług. Także na 12 604 H brak potwierdzenia pełnego zakończenia emisji. Zmiany styczniowe pozostają do weryfikacji po faktycznym uruchomieniu/wyłączeniu.
- **16°E, 23,5°E:** w dostępnych wykazach nie potwierdzono nowych zmian wymagających wydania. Nie stwierdzono nowszej potwierdzonej kolejności dekoderów operatorów. Nie zmieniano IPTV, kamer, radia ani bukietów wyłączonych z automatycznej aktualizacji.
- Walidacja wszystkich ZIP-ów, referencji i indeksów oraz testy lokalne zakończone pomyślnie. Pozostałe pliki bukietów zachowano bez zmian. Nie testowano odbioru na fizycznym tunerze.

Źródła: [SatIndex: stara emisja CANAL+ Seriale HD](https://www.satindex.de/channel/40208/), [KingOfSat: historia](https://es.kingofsat.tv/channelhistory.php?ch=13804), [aktualna emisja](https://en.kingofsat.tv/detail-canalplusseriale-hd), [SatIndex: aktualizacje](https://www.satindex.de/update.php), [12 634 H](https://www.satindex.de/frequenz/12633/), [12 604 H](https://www.satindex.de/frequenz/12604/), [KingOfSat: zmiany](https://en.kingofsat.net/new.php), [usunięcia](https://en.kingofsat.info/removed.php), [Vhannibal Motor](https://www.vhannibal.net/).

## Kontrola nocna 28.12.2026 (00:00 czasu polskiego)

W dostępnych aktualizacjach do 27.12 nie potwierdzono nowych zmian wymagających wydania archiwów ZIP. Wszystkie trzy listy mają nadal datę wydania 26.12.2026. Potwierdzono zgodność identyfikatorów plików ZIP z poprzednią kontrolą. Dostępność źródeł jest częściowa: LyngSat niedostępny, Vhannibal Motor nadal z 24.12.2026, aktualizacja wykazów pozycji orbitalnych KingOfSat nierównomierna; bieżący wykaz zmian i usunięć KingOfSat był dostępny.

| Wariant | Wydanie | Ostatnia zmiana SAT | Wynik |
| --- | --- | --- | --- |
| 13E IPTV | 2026-12-26 | 26.12.2026 | Bez nowych potwierdzonych zmian w dostępnych danych |
| 13E 19.2E IPTV | 2026-12-26 | 26.12.2026 | Bez nowych potwierdzonych zmian w dostępnych danych |
| 13E 19.2E 16E 23E IPTV | 2026-12-26 | 26.12.2026 | Bez nowych potwierdzonych zmian w dostępnych danych |

- **13°E:** SatIndex 27.12 odnotował zmianę rozdzielczości PRIMASET 149 (12 577 H) oraz tymczasowy przekaz na 12 610 V. Nie ma dowodu zmiany identyfikatora usługi; feedu nie dodano. Na transponderze 10 796 V wykaz nadal zawiera dotychczasowe emisje Eleven Sports 1–4, CANAL+ 1 HD i kanałów MWE. Nie potwierdzono wcześniejszego zakończenia emisji. Eleven Extra pozostaje przed zapowiedzianym regularnym startem 01.01.2027.
- **19,2°E:** 27.12 Die Neue Zeit TV przejściowo zmienił rozdzielczość na SD i ponownie na HD. Nie potwierdzono zmiany referencji. Zgłoszenie możliwych wyłączeń na 12 604 H nadal nie ma niezależnego potwierdzenia. Zachowano dotychczasowe pozycje i oczekiwanie na faktyczne zmiany styczniowe.
- **16°E i 23,5°E:** najnowsze dostępne wykazy nie wskazują nowych zmian do wdrożenia po poprzedniej kontroli. Wykaz usunięć KingOfSat nie zawiera nowej potwierdzonej zmiany w zakresie trzech list.
- Odczytano także oficjalny PDF Polsat Box (stan 01.12.2026), wykaz CANAL+ w SAT Kurier (stan 22.12.2026) i wykaz Orange TV SAT (stan 01.10.2024). Nie potwierdzono nowszej obowiązującej kolejności satelitarnych dekoderów. Nie zmieniano IPTV, kamer, radia internetowego ani bukietów wyłączonych z automatycznej aktualizacji.

Źródła: [SatIndex](https://www.satindex.de/update.php), [10 796 V](https://www.satindex.de/frequenz/10796/), [12 604 H](https://www.satindex.de/frequenz/12604/), [KingOfSat: zmiany](https://en.kingofsat.info/new), [usunięcia](https://en.kingofsat.info/removed.php), [Vhannibal Motor](https://www.vhannibal.net/), [Polsat Box, PDF 01.12](https://api.plus.pl/file/regulations_lp/cp/noweepg/30-11-2026/uk%C5%82ad_kana%C5%82%C3%B3w_telewizja_satelitarna_polsat_box_01.12.2026.pdf), [CANAL+](https://satkurier.pl/news/234200/lista-kanalow-canal.html), [Orange TV SAT](https://nasz.orange.pl/t5/Telewizja/Lista-kana%C5%82%C3%B3w-Orange-telewizja-satelitarna/td-p/135605), [Eleven Extra](https://satkurier.pl/news/254812/eleven-extra-w-canal-wiadomo-kto-obejrzy-nowy-kanal-bez-doplat.html). Kontrola nie obejmowała odbioru na fizycznym tunerze.

## Kontrola nocna 27.12.2026 (00:00 czasu polskiego)

W dostępnych danych nie potwierdzono nowych zmian wymagających wydania ZIP. Wszystkie trzy listy pozostają w wydaniu z 26.12.2026. Porównano najnowszy dostępny skan Vhannibal Motor z 24.12.2026 (lamedb), aktualności SatIndex do 26.12 oraz KingOfSat. Kontrola ograniczona dostępnością i aktualnością źródeł: LyngSat niedostępny, wykaz usunięć KingOfSat niedostępny, aktualny PDF Polsat Box niedostępny.

| Wariant | Wydanie | Ostatnia zmiana SAT | Wynik |
| --- | --- | --- | --- |
| 13E IPTV | 2026-12-26 | 26.12.2026 | Bez nowych potwierdzonych zmian w dostępnych danych |
| 13E 19.2E IPTV | 2026-12-26 | 26.12.2026 | Bez nowych potwierdzonych zmian w dostępnych danych |
| 13E 19.2E 16E 23E IPTV | 2026-12-26 | 26.12.2026 | Bez nowych potwierdzonych zmian w dostępnych danych |

- **13°E:** SatIndex 25.12 podaje aktualną nazwę Sender Neu Jerusalem (11 179 H, SID 4910, TSID 13300). Nazwa i referencja są już prawidłowe w obu bazach i dwóch bukietach każdego wariantu; zmiana PCR PID nie wymaga zmiany referencji. Dwa nowe przekazy 26.12 są tymczasowymi feedami. Nie potwierdzono zakończenia starych emisji Eleven Sports ani wcześniejszego wyłączenia kanałów MWE; zapowiedzi na styczeń nadal do obserwacji.
- **19,2°E:** wedotv Movies jest już na aktualnej referencji SID 28536 (12 604 H) w obu wariantach. Automatyczne zgłoszenie możliwego zakończenia siedmiu innych usług na tym transponderze pozostaje bez wystarczającego niezależnego potwierdzenia. Planowane zmiany na 11 053 H od 01.01.2027 pozostają do weryfikacji po faktycznym uruchomieniu.
- **23,5°E:** wycofane 26.12 emisje STORY4 HU oraz STORY4 HU. na 12 344 H nie występują w aktualnym archiwum. Zachowano odrębną usługę Story 4 (SID 21169, 12 188 H), dostępną w trzech dotychczasowych bukietach. Tymczasowego Test3 na 12 110 H nie dodano. **16°E:** brak nowych potwierdzonych zmian referencji.
- Nie znaleziono nowego obowiązującego wykazu kolejności satelitarnych dekoderów CANAL+, Polsat Box ani Orange TV SAT. Nie zmieniano IPTV, kamer, radia internetowego ani bukietów wyłączonych z automatycznej aktualizacji.

Źródła: [SatIndex](https://www.satindex.de/update.php), [SatIndex: 11 179 H](https://www.satindex.de/frequenz/11179/), [SatIndex: 12 604 H](https://www.satindex.de/frequenz/12604/), [KingOfSat](https://en.kingofsat.info/new), [Vhannibal Motor](https://www.vhannibal.net/), [Polsat Box](https://sklep.polsatbox.pl/noweepg), [CANAL+](https://media.pl.canalplus.com/), [Orange TV SAT](https://nasz.orange.pl/t5/Telewizja/Lista-kana%C5%82%C3%B3w-Orange-telewizja-satelitarna/td-p/135605). Kontrola nie obejmowała odbioru na fizycznym tunerze.

## Kontrola nocna 26.12.2026 (00:00 czasu polskiego)

Wydanie SAT dla wszystkich trzech wariantów. Na Hot Birdzie poprawiono identyfikator oryginalnej sieci (ONID) transpondera 11 566 H, TSID 15300, SR 29900, FEC 3/4, DVB-S2/8PSK: z 318 na 1. SatIndex zgłosił zmianę 22.12; Vhannibal Motor z 22.12 potwierdza w lamedb ONID 1 dla sześciu usług, KingOfSat potwierdza NID 1 i ten sam TSID. Pozostałe parametry i nazwy bez zmian.

| Wariant | Wydanie | Ostatnia zmiana SAT | Wynik |
| --- | --- | --- | --- |
| 13E IPTV | 2026-12-26 | 26.12.2026 | 6 stacji, 17 poprawionych referencji |
| 13E 19.2E IPTV | 2026-12-26 | 26.12.2026 | 6 stacji, 17 poprawionych referencji |
| 13E 19.2E 16E 23E IPTV | 2026-12-26 | 26.12.2026 | 6 stacji, 17 poprawionych referencji |

- Qatar TV HD (SID 798), TRT Arabi HD (799), TRT World HD (803), BAHRAIN TV (806), France 24 HD (francuski, 807) i France 24 HD (angielski, 808): aktualizacja kluczy w lamedb i lamedb5, 17 zwykłych referencji DVB w pięciu dotychczasowych bukietach każdego ZIP-a. Kolejność, nazwy, typ usług oraz namespace pozostają bez zmian. Poprawiono zgodność referencji potrzebnych do EPG i piconów; nie weryfikowano ich na fizycznym odbiorniku.
- Astra 19,2°E: zgłoszenie automatycznego skanu SatIndex z 25.12 dotyczące możliwego zakończenia kilku emisji na 12 604 H nie jest samodzielnym potwierdzeniem wyłączenia. Bez zmian do czasu niezależnego potwierdzenia. Przyszłe przejęcie miejsc na 11 053 H po tagesschau24, ONE i ARD alpha oraz zapowiedziane przeniesienia polskich stacji na Hot Birdzie nadal do obserwacji.
- 16°E i 23,5°E: brak nowych potwierdzonych zmian w dostępnych danych. LyngSat niedostępny, Vhannibal Motor nadal z 22.12, KingOfSat z nierówną aktualnością danych. Nie znaleziono nowego obowiązującego wykazu kolejności satelitarnych dekoderów CANAL+, Polsat Box i Orange; bieżący PDF Polsat Box niedostępny.
- Nie zmieniano IPTV, kamer, radia internetowego ani bukietów wyłączonych z automatycznej aktualizacji. Pozostałe pliki bukietów i ich kolejność zachowano.

Źródła: [SatIndex: 11 566 H](https://www.satindex.de/frequenz/11566/), [SatIndex: aktualizacje](https://www.satindex.de/update.php), [KingOfSat: transponder 153](https://kingofsat.tv/freqs.php?filtre=no&lim=0&ordre=date_maj&standard=All&tp=253), [KingOfSat: aktualności](https://en.kingofsat.info/new), [Vhannibal Motor](https://www.vhannibal.net/), [Polsat Box](https://sklep.polsatbox.pl/noweepg), [CANAL+](https://media.pl.canalplus.com/), [Orange TV SAT](https://nasz.orange.pl/t5/Telewizja/Lista-kana%C5%82%C3%B3w-Orange-telewizja-satelitarna/td-p/135605).

## Kontrola nocna 25.12.2026 (00:00 czasu polskiego)

W dostępnych danych nie potwierdzono nowych zmian referencji, nazw usług ani składu bukietów wymagających wydania ZIP. Ostatnie wydanie pozostaje z 23.12.2026. Kontrola ograniczona: najnowsza dostępna lista Vhannibal Motor nadal pochodzi z 22.12; LyngSat był niedostępny, a katalog KingOfSat ma nierówną aktualność danych.

| Wariant | Wydanie | Ostatnia zmiana SAT | Wynik |
| --- | --- | --- | --- |
| 13E IPTV | 2026-12-23 | 23.12.2026 | Bez nowych potwierdzonych zmian w dostępnych danych |
| 13E 19.2E IPTV | 2026-12-23 | 23.12.2026 | Bez nowych potwierdzonych zmian referencji; tagesschau24 do obserwacji |
| 13E 19.2E 16E 23E IPTV | 2026-12-23 | 23.12.2026 | Bez nowych potwierdzonych zmian referencji; tagesschau24 do obserwacji |

- **13°E:** SatIndex 24.12 odnotował krótkotrwały przekaz na 11 618 H. Nie dodano tymczasowego feedu. ONID 11 566 H nadal do obserwacji; ostatni dostępny pomiar 22.12.
- **19,2°E:** nadawca tagesschau24 zakończył regularny program informacyjny 24.12, pozostawiając komunikat dla widzów. SES zapowiada przejęcie miejsc na 11 053 H (SID 10375–10377) przez DMF 1 HD, DMF 3 HD i TELEGOLD HD od 01.01.2027. Zachowano dotychczasowe referencje do czasu potwierdzenia faktycznego uruchomienia nowych usług i ich nazw; plansza nie jest jeszcze nową stacją.
- **16°E:** SatIndex odnotował zmianę VIDEO/PCR PID TV 3 Medias na 51 (11 387 H) bez zgłoszenia zmiany identyfikatora usługi lub transpondera. Nie wymaga to zmiany odwołania w bukiecie Enigma2. **23,5°E:** brak nowych potwierdzonych zmian do wdrożenia w dostępnych aktualizacjach. Zmiany KingOfSat z 24.12 dotyczą innych pozycji orbitalnych.
- Nie znaleziono nowego obowiązującego wykazu kolejności satelitarnych dekoderów CANAL+, Polsat Box i Orange. Bieżące PDF Polsat Box nie było dostępne w odczycie strony. Zapowiedziane zmiany polskich kanałów na 01.01.2027 pozostają do potwierdzenia po ich wejściu w życie.
- IPTV, kamery, radio internetowe oraz bukiety wyłączone z automatycznej aktualizacji pozostają bez zmian.

Źródła: [SatIndex](https://www.satindex.de/update.php), [KingOfSat](https://en.kingofsat.net/news.php), [Vhannibal](https://www.vhannibal.net/), [ARD: zakończenie tagesschau24](https://www.tagesschau.de/mehr/tagesschau24-nachrichten-102.html), [SES/Astra: nowe kanały od 1 stycznia](https://astra.de/drei-neue-hd-programme-ueber-astra-192deg-ost), [Polsat Box](https://sklep.polsatbox.pl/noweepg), [CANAL+](https://media.pl.canalplus.com/), [Orange TV SAT](https://nasz.orange.pl/t5/Telewizja/Lista-kana%C5%82%C3%B3w-Orange-telewizja-satelitarna/td-p/135605). Kontrola nie obejmowała odbioru na fizycznym tunerze.

## Kontrola nocna 24.12.2026 (00:00 czasu polskiego)

W dostępnych źródłach nie potwierdzono nowych zmian satelitarnych po wydaniu z 23.12.2026. Archiwa ZIP i daty wydania pozostają bez zmian. Zakres weryfikacji był ograniczony: LyngSat był niedostępny, KingOfSat informuje o opóźnieniach, a najnowszy dostępny skan Vhannibal Motor nadal pochodzi z 22.12.

| Wariant | Wydanie | Ostatnia zmiana SAT | Wynik |
| --- | --- | --- | --- |
| 13E IPTV | 2026-12-23 | 23.12.2026 | Bez nowych potwierdzonych zmian w dostępnych danych |
| 13E 19.2E IPTV | 2026-12-23 | 23.12.2026 | Bez nowych potwierdzonych zmian w dostępnych danych |
| 13E 19.2E 16E 23E IPTV | 2026-12-23 | 23.12.2026 | Bez nowych potwierdzonych zmian w dostępnych danych |

- SatIndex: 23.12 zgłoszono tymczasowy przekaz (feed) na Hot Birdzie, nie stałą zmianę programu. KingOfSat potwierdził wcześniej usunięty ZAD TV. Na 19,2°E, 16°E i 23,5°E nie znaleziono nowej, dostatecznie potwierdzonej zmiany w dostępnych aktualizacjach. ONID 11 566 H nadal do obserwacji, bez nowego pomiaru potwierdzającego trwałość.
- Nie znaleziono nowej obowiązującej kolejności satelitarnych list CANAL+, Polsat Box i Orange. Zapowiedziane na 01.01.2027 zmiany (m.in. Eleven Extra oraz zakończenie emisji SAT Music TV, Music Gold, Power TV i Home TV) będą weryfikowane po ich faktycznym wejściu w życie. Nie usuwano działających kanałów na podstawie zapowiedzi.
- Nie zmieniano IPTV, kamer, radia internetowego ani bukietów wyłączonych z automatycznej aktualizacji.

Źródła: [SatIndex](https://www.satindex.de/update.php), [KingOfSat](https://en.kingofsat.net/news.php), [Vhannibal Motor](https://www.vhannibal.net/), [Polsat Box](https://sklep.polsatbox.pl/noweepg), [Orange TV SAT](https://nasz.orange.pl/t5/Telewizja/Lista-kana%C5%82%C3%B3w-Orange-telewizja-satelitarna/td-p/135605), [SAT Kurier: zmiany MWE](https://satkurier.pl/news/254814/cztery-kanaly-mwe-znikaja-z-satelity-gdzie-je-ogladac-od-2027-roku.html) i [Eleven Extra](https://satkurier.pl/news/254812/eleven-extra-w-canal-wiadomo-kto-obejrzy-nowy-kanal-bez-doplat.html). Kontrola nie obejmowała odbioru na fizycznym tunerze.

## Kontrola nocna 23.12.2026 (00:00 czasu polskiego)

Wydanie SAT dla wszystkich trzech wariantów. Zachowano poprawkę Hyperion X3 z poprzedniego wydania. Nie zmieniano IPTV, kamer, radia internetowego ani bukietów wyłączonych z automatycznej aktualizacji.

| Wariant | Wydanie | Ostatnia zmiana SAT | Zmiany |
| --- | --- | --- | --- |
| 13E IPTV | 2026-12-23 | 23.12.2026 | ZAD TV i NovastarsHD |
| 13E 19.2E IPTV | 2026-12-23 | 23.12.2026 | ZAD TV, NovastarsHD, Radio Naiz |
| 13E 19.2E 16E 23E IPTV | 2026-12-23 | 23.12.2026 | ZAD TV, NovastarsHD, Radio Naiz |

- **Hot Bird 13°E:** zakończona emisja ZAD TV (11747 H, SID 9509, TSID 5103) usunięta z dwóch miejsc w każdej liście i obu baz usług. NovasummerHD otrzymał aktualną nazwę NovastarsHD (12130 H, SID 15502, TSID 7100); referencje oraz miejsca w dwóch bukietach bez zmian. Parole di Vita ponownie nadaje na tej samej częstotliwości i ma już prawidłowy wpis.
- **Astra 19,2°E:** NAIZ irratia przemianowano na Radio Naiz w dwóch istniejących emisjach radia satelitarnego (11068 V i 11376 V). Nie zmieniono referencji ani radia internetowego. Testy/powtórzenia Movistar+ pozostawiono do potwierdzenia docelowych emisji.
- **16°E i 23,5°E:** porównano dostępne skany; bez nowych jednoznacznie potwierdzonych zmian do wdrożenia. Bez nowych potwierdzonych zmian kolejności satelitarnych dekoderów CANAL+, Polsat Box i Orange.
- **Do kolejnej weryfikacji:** 11566 H Hot Bird, TSID 15300: SatIndex raportuje ONID 318 → 1, Vhannibal ma ONID 1. Ze względu na wcześniejsze powtarzające się zmiany tego identyfikatora oraz wpływ na EPG/picony pozostawiono aktualne referencje do czasu potwierdzenia trwałości.

Źródła: [SatIndex, aktualizacje 22.12](https://www.satindex.de/update.php), [NovastarsHD, SID i parametry](https://www.satindex.de/channel/35842/), Vhannibal Motor 22.12.2026, [KingOfSat](https://en.kingofsat.info/new) (ostrzeżenie o opóźnieniu danych), [LyngSat](https://www.lyngsat.com/Hotbird-13G.html) (starsze dane referencyjne), [Polsat Box, kolejność](https://sklep.polsatbox.pl/noweepg). Kontrola nie obejmowała odbioru na fizycznym tunerze.

## Wydanie z 22.12.2026

Wszystkie trzy listy mają datę **2026-12-22**. W AIO Panelu wybierz **Listy kanałów**, a następnie wariant zgodny z instalacją antenową. Po instalacji datę można sprawdzić w bukiecie **AIO - Aktualne zmiany**.

### Poprawka dla Hyperiona X3

W drugim wierszu bukietu **AIO - Aktualne zmiany** widnieje teraz **Hyperion X3** i liczba poprawionych wpisów DVB. W wersji 13E poprawiono 5 wpisów, w 13E 19.2E poprawiono 13, a w 13E 19.2E 16E 23E poprawiono 16. Data wydania pozostaje ta sama.

Usunięto nadmiarowe pole w odwołaniach do stacji. W starszych wersjach Enigmy2 mogło ono powodować przerwanie uruchamiania po restarcie tunera. W 13E dotyczyło to dwóch wpisów Telecupole oraz EBU 1 ENC, EBU 2 ENC i EBU 3 ENC. Wszystkie kanały zachowały swoje miejsca. Poprawka nie zmienia baz kanałów, IPTV, kamer, radia ani bukietów SKY DE iCam i IPTV TVP.

### Bukiet AIO - Aktualne zmiany (22.12.2026)

W bukiecie widać datę i wariant listy, przykłady stacji dodanych w Polsat Box i CANAL+ oraz zmiany dla poszczególnych satelitów. Ostatnie sześć wierszy zawiera osobne podsumowania IPTV i kamer. Wariant 13E zajmuje 14 wierszy, 13E 19.2E zajmuje 15, a lista z czterema satelitami zajmuje 16. Pełny [wykaz zmian](#szczegółowy-wykaz-zmian) jest dostępny poniżej.

Przy pełnej wymianie AIO Panel 18.2.4 wczytuje opis razem z całą listą. Zachowaj kopię własnych bukietów przed taką instalacją. Tryb „Aktualizuj SAT” zachowuje dotychczasowe IPTV i bukiety złożone wyłącznie z opisów, więc data widoczna w tym trybie może być wcześniejsza.

| Wariant | Zmiany satelitarne |
| --- | --- |
| [13E IPTV](../archives/Polska_13E_AIO_Panel.zip) | Na końcu Polsat Box dopisano 21 stacji, a w CANAL+ 17. Poprawiono typy usług ACISPORT TV HD i Super! |
| [13E 19.2E IPTV](../archives/Polska_13E_19E_AIO_Panel.zip) | Zmiany z 13°E oraz korekty 43 francuskich stacji w 108 miejscach. Dodano 8 równoległych przekazów Movistar+ i 2 austriackie HD. Usunięto 12 starych wpisów ALT_ i Olympia TV. Z bukietów wycofano też 7 nienazwanych wpisów z 12 363 V. |
| [13E 19.2E 16E 23E IPTV](../archives/Polska_13E_19E_16E_23E_AIO_Panel.zip) | Zmiany z 13°E i 19,2°E oraz dwie emisje Big Brother VIP na 16°E. Na 23,5°E zaktualizowano nazwy ZTV, KTV Zrenjanin i Tring Comedy. |

W Polsat Box doszły m.in. TVN 24 HD, TVN24 BiS HD, Cartoon Network HD i TVN Fabuła HD, a w CANAL+ m.in. Wydarzenia 24 HD, TV Republika i Polsat Doku HD. Uzupełnienia korzystają z istniejących usług Hot Birda. Zachowano pozycje wcześniejszych wpisów w obu bukietach oraz przypisania EPG. Numeracja AIO może się różnić od numeracji dekoderów operatorów. Bukiet Orange Polska pozostaje bez zmian.

Na 19,2°E poprawiono m.in. odwołania do beIN Sports Max 7–10 i regionalnych stacji France 3. Cztery dotychczasowe blokady rodzicielskie przeniesiono na aktualne identyfikatory tych samych stacji. Liczba blokad się nie zmieniła.

### IPTV i kamery w każdej paczce

| Rodzaj | Przed | Dodane | Zmienione adresy | Usunięte | Po |
| --- | ---: | ---: | ---: | ---: | ---: |
| IPTV bez chronionego bukietu TVP i radia | 3619 | 18 | 3 | 80 | 3557 |
| Kamery | 1282 | 14 | 7 | 85 | 1211 |

Dodano m.in. dlaCiebie.tv, TVK SMNT z Nowego Tomyśla oraz kamery z Soliny, Polańczyka, Myślenic i znad jeziora Wigry. TV Imperium oraz siedem kamer otrzymały nowe adresy. We wszystkich 32 nowych i 10 poprawionych źródłach dwukrotnie potwierdzono obecność wideo.

Kontrola objęła 4901 dotychczasowych adresów. Po co najmniej czterech próbach usunięto 159 adresów z błędem 404, 4 zakończone transmisje i 2 adresy z błędami DNS. Pozostawiono 454 wpisy, których odbioru nie udało się potwierdzić. W tej grupie 394 zwracały odmowę dostępu HTTP 403, a pozostałe obejmują m.in. emisje okresowe i przekroczenia czasu oczekiwania.

### Szczegółowy wykaz zmian

<details>
<summary>Hot Bird 13°E — wszystkie trzy listy</summary>

**Polsat Box** otrzymał 21 pozycji.

- TVN 24 HD, TVN24 BiS HD, TVN Turbo HD, Disney Junior, Cartoon Network HD, Cartoonito HD i TVN Style HD.
- WP, Romance TV HD, Ale Kino+ HD, TVN Fabuła HD, ARTE HD i TVC.
- Viasat True Crime, TeenNick, MiniMini+ HD, teleTOON+ HD, Planete+ HD, Food Network HD, CANAL+ Kuchnia HD i CANAL+ Domo HD.

**CANAL+** otrzymał 17 pozycji.

- ZOOM TV, Wydarzenia 24 HD, wPolsce24, TV Republika, Polsat Doku HD, Polsat Games HD i Polsat Rodzina HD.
- Polsat Viasat History HD, Polsat Viasat Explore HD i Polsat Viasat Nature HD.
- STARS.TV, 4Fun.TV, 4Fun Kids, 4Fun Dance, Disco Polo Music, TV Okazje i Mango.

</details>

<details>
<summary>Astra 19,2°E — oba warianty z Astrą</summary>

Korekty francuskich usług objęły także franceinfo. Zaktualizowano JOYN Mediathek Austria, TELEGOLD i CNBC Europe. Poniżej podano dodatkowe przekazy.

| Częstotliwość | Stacje |
| --- | --- |
| 11 097 V | Disney Channel, M+ Originales, AXN, STAR Channel |
| 11 156 V | M+ Acción, M+ Drama, La 2, M+ Comedia |
| 11 464 H | SAT.1 HD Austria, ProSieben HD Austria |

</details>

<details>
<summary>Eutelsat 16°E i Astra 23,5°E — wariant z czterema satelitami</summary>

Na 16°E dodano Big Brother VIP 1 i Big Brother VIP 2 z 10 762 H. Na 23,5°E w miejsce Turizam, Klan TV i Top Channel wpisano odpowiednio ZTV, KTV Zrenjanin i Tring Comedy.

</details>

<details>
<summary>IPTV i kamery — wszystkie trzy listy</summary>

| Kraj | Dodane kanały IPTV |
| --- | --- |
| Polska | dlaCiebie.tv, TVK SMNT z Nowego Tomyśla |
| Czechy i Słowacja | Mňau TV, Polar TV, MTR – Ružomberok, Senzi TV |
| Niemcy | Altenburg TV, DW Russian, FrankenPlus, Sachsen Eins, Niederbayern TV, Zwei Music Television |
| Austria | KIT-TV |
| Włochy | 50 Canale, Bergamo TV, TeleArena, Telechiara, Telemantova |

Zmieniono adresy TV Imperium, 9X Jhakaas i 9X Tashan.

**14 nowych kamer** obejmuje Inowrocław, Nową Rudę, Otmuchów, Stryszawę, Myślenice, Solinę, Polańczyk, jezioro Wigry z wieży w Kruszniku, dwie lokalizacje w Warszawie (PKiN i gniazdo sokołów na Żeraniu), Cabra de Mora, Torquay i dwa widoki z lądowiska Chiusdino. Zmieniono też adresy kamery w Skwierzynie i sześciu kamer na Węgrzech.

</details>

Bukiety **AIO - SKY DE iCam** oraz **AIO-IPTV TVP** zachowały oryginalną zawartość i miejsce w spisie. TVP pozostaje pierwszym bukietem IPTV i wymaga działającej wtyczki **AIO TVP Live**. Radio bez zmian.

Parametry satelitarne porównano z [wykazem Polsat Box](https://mr-orbita.pl/tabele/cp/), [wykazem CANAL+](https://mr-orbita.pl/tabele/canal/), [bazą DVB z 20 grudnia](https://github.com/oe-alliance/oe-alliance-settings/commit/2974d66799b223d97d6fff4a8f73d64c2ec336ca), [SatIndex](https://www.satindex.de/update.php) i [KingOfSat](https://en.kingofsat.info/news23.5E). Kontrole [dotychczasowych strumieni](https://github.com/OliOli2013/PanelAIO-Lists/actions/runs/50996029361), [próbek wideo](https://github.com/OliOli2013/PanelAIO-Lists/actions/runs/50998617821) i [ponowne próby](https://github.com/OliOli2013/PanelAIO-Lists/actions/runs/50998954700) wykonano z serwerów testowych. Odbiór na fizycznym tunerze i dostępność z polskiej sieci mogą się różnić.

## Historia kontroli przed wydaniem

**Kontrola nocna: 22.12.2026, 00:00 czasu polskiego.**

| Lista | Wynik kontroli | Ostatnie wydanie | Ostatnia zmiana kanałów SAT |
| --- | --- | --- | --- |
| AIO Team 13E IPTV | Kontrola nocna (00:00): bez potwierdzonych zmian satelitarnych. | 17.12.2026 | 14.12.2026 |
| AIO Team 13E 19.2E IPTV | Kontrola nocna (00:00): bez potwierdzonych zmian satelitarnych. | 20.12.2026 | 20.12.2026 |
| AIO Team 13E 19.2E 16E 23E IPTV | Kontrola nocna (00:00): bez potwierdzonych zmian satelitarnych. | 20.12.2026 | 20.12.2026 |

Na Astrze 19,2°E pomiar z 21.12, godz. 23:26 potwierdza obecność obu emisji algierskich na 12 552 V. Na 11 406 V SatIndex wykazał sygnał przy testowych nazwach M+ Documentales i M+ VAMOS 3; porównanie źródeł nie potwierdziło docelowej zmiany, więc pozostawiono istniejące pozycje. Dla Hot Birda 13°E, Eutelsata 16°E i Astry 23,5°E nie potwierdzono zmian wymagających wydania. Nie znaleziono nowszej potwierdzonej kolejności kanałów na dekoderach CANAL+, Polsat Box i Orange TV SAT. ZIP-y i manifest bez zmian.

Źródła: [SatIndex – zmiany](https://www.satindex.de/update.php), [12 552 V](https://www.satindex.de/frequenz/12552/), [11 406 V](https://www.satindex.de/frequenz/11406/), [KingOfSat – Hot Bird](https://en.kingofsat.info/news13E), [Astra 19,2°E](https://en.kingofsat.info/news19.2E), [Eutelsat 16°E](https://en.kingofsat.info/news16E), [Astra 23,5°E](https://en.kingofsat.info/news23.5E), [Vhannibal](https://www.vhannibal.net/), [CANAL+](https://satkurier.pl/news/254427/canal-przestawia-kanaly-od-1-grudnia-miejsce-pod-eleven-extra.html), [Polsat Box](https://sklep.polsatbox.pl/noweepg), [Orange TV SAT](https://nasz.orange.pl/t5/Telewizja/Lista-kana%C5%82%C3%B3w-Orange-telewizja-satelitarna/td-p/135605).

### Wcześniejsza kontrola zastępująca noc 21.12.2026

**Kontrola wykonana wcześniej: 20.12.2026, 21:56 czasu polskiego (zamiast kontroli zaplanowanej na 21.12.2026, 00:00).**

| Lista | Wynik kontroli | Ostatnie wydanie | Ostatnia zmiana kanałów SAT |
| --- | --- | --- | --- |
| AIO Team 13E IPTV | Bez potwierdzonych nowych zmian SAT. | 17.12.2026 | 14.12.2026 |
| AIO Team 13E 19.2E IPTV | Bez potwierdzonych nowych zmian SAT. | 20.12.2026 | 20.12.2026 |
| AIO Team 13E 19.2E 16E 23E IPTV | Bez potwierdzonych nowych zmian SAT. | 20.12.2026 | 20.12.2026 |

Na Hot Birdzie odnotowano zmienną rozdzielczość PRIMASET 149 i krótkotrwałą transmisję techniczną, bez potwierdzonej zmiany list. Na Astrze 19,2°E informacja o możliwym wyłączeniu Canal Algérie i Algérie 3 nie potwierdziła się w bieżącym wykazie transpondera 12 552 V z pomiarem obu emisji. Na 16°E i 23,5°E nie potwierdzono nowych zmian wymagających wydania. Nie znaleziono nowszej potwierdzonej kolejności kanałów na dekoderach CANAL+, Polsat Box i Orange TV SAT. Pliki ZIP, manifest, IPTV, kamery i radio bez zmian.

Źródła: [SatIndex – zmiany](https://www.satindex.de/update.php), [SatIndex – 12 552 V](https://www.satindex.de/frequenz/12552/), [KingOfSat – aktualizacje](https://en.kingofsat.info/new), [Vhannibal](https://www.vhannibal.net/), [CANAL+](https://satkurier.pl/news/234200/lista-kanalow-canal.html), [Polsat Box](https://sklep.polsatbox.pl/noweepg), [Orange TV SAT](https://nasz.orange.pl/t5/Telewizja/Lista-kana%C5%82%C3%B3w-Orange-telewizja-satelitarna/td-p/135605).

### Poprzednia kontrola: 20.12.2026, 00:00 czasu polskiego

| Lista | Wynik kontroli | Ostatnie wydanie | Ostatnia zmiana kanałów SAT |
| --- | --- | --- | --- |
| Hot Bird 13°E | Kontrola nocna (00:00): bez potwierdzonych zmian satelitarnych. | 17.12.2026 | 14.12.2026 |
| Hot Bird 13°E + Astra 19,2°E | Astra 19,2°E: usunięto stary wpis M+ VAMOS SD (SID 30516); wersje HD bez zmian. | 20.12.2026 | 20.12.2026 |
| Hot Bird 13°E + Astra 19,2°E + Eutelsat 16°E + Astra 23,5°E | Astra 19,2°E: usunięto stary wpis M+ VAMOS SD (SID 30516); wersje HD bez zmian. | 20.12.2026 | 20.12.2026 |

### Przywrócenie TVP (17.12.2026)

We wszystkich trzech wariantach jako pierwszy bukiet IPTV wraca **AIO-IPTV TVP**: 42 unikalne wpisy zachowane z wersji sprzed przebudowy, w tym 16 regionów TVP3, kanały tematyczne i transmisje. Źródło: AIO TVP Live na tunerze (127.0.0.1:17989); konieczny działający lokalny serwis. [Instrukcja AIO TVP Live i pobieranie dla VIP](https://aio-iptv-projekt.pages.dev/plugin-aio-tvp-live). Nie przywrócono duplikatów Streamlink ani archiwalnych nieaktywnych emisji. Dostępność transmisji wymaga testu na tunerze.

### Poprawka wydania (15.12.2026)

We wszystkich trzech wariantach usunięto bukiet „AIO - TEST/Techniczne” po zgłoszeniu awarii. Pozostałe bukiety, dane kanałów satelitarnych, IPTV, kamery i radio są bez zmian.

### Wynik kontroli (20.12.2026)

- **Astra 19,2°E:** SID 30516 na 11 156 V nie nadaje już M+ VAMOS SD. Usunięto stary wpis z bukietu Movistar+. W bazie DVB pozostawiono bieżącą nazwę kodowanego testu **M+ DRAMA DUPLI.**, bez dodawania go jako kolejnej pozycji. Wersje M+ VAMOS HD pozostały na swoich miejscach.
- **Hot Bird 13°E, Eutelsat 16°E i Astra 23,5°E:** brak potwierdzonych nowych zmian wymagających wydania. Nie potwierdzono nowszej kolejności CANAL+, Polsat Box ani Orange TV SAT. IPTV, kamery i radio bez zmian.

Źródła: [KingOfSat – Astra](https://en.kingofsat.info/news19.2E), [SatIndex](https://www.satindex.de/update.php), [Vhannibal Motor, 18.12](https://www.vhannibal.net/), [kolejność CANAL+](https://satkurier.pl/news/234200/lista-kanalow-canal), [Polsat Box](https://sklep.polsatbox.pl/noweepg), [Orange TV SAT](https://nasz.orange.pl/t5/Telewizja/Lista-kana%C5%82%C3%B3w-Orange-telewizja-satelitarna/td-p/135605).

### Wynik kontroli (19.12.2026)

- **Astra 19,2°E:** usunięto 10 wyłączonych emisji (DYN Sport Mix i dziewięć kanałów HighView) z 12 110 H oraz 12 nieczynnych kopii HD z 12 640 V i 12 670 V. Nie wskazujemy niepotwierdzonej częstotliwości zastępczej Serien+. Dodano odrębny **kodowany test SAT.2 HD** (11 671 H, SID 5313) w HD+; dotychczasowy test SD FTA bez zmian. SID 30057 na 11 097 V przejął **STAR Channel**: usunięto wpis DAZN Moto GP ze Sportu, a w Movistar+ zachowano dotychczasowe referencje STAR bez dodawania kolejnego dubla.
- **Astra 23,5°E:** usunięto wyłącznie nieczynną kopię **Story 4.** (12 188 H, SID 21170). Sąsiedni Story 4 (SID 21169) oraz Story 4 CZ pozostały.
- **Hot Bird 13°E i Eutelsat 16°E:** bez potwierdzonych zmian wymagających wydania. Nie potwierdzono nowej kolejności CANAL+, Polsat Box ani Orange TV SAT. IPTV, kamery i radio bez zmian.

Źródła: [KingOfSat – Astra](https://en.kingofsat.info/news19.2E), [SatIndex](https://www.satindex.de/update.php), [Vhannibal Motor, 18.12](https://www.vhannibal.net/), [SatKurier – HighView](https://satkurier.pl/news/254707/wielkie-wylaczenie-10-kanalow-fta-opuscilo-astre-19-2e.html), [Mundoplus – Movistar+](https://www.mundoplus.tv/tv-digital/movistar-plus-acelera-la-transformacion-de-su-television-por-satelite-con-los-primeros-apagados-en-sd/), [Polsat Box](https://sklep.polsatbox.pl/noweepg), [Orange TV SAT](https://nasz.orange.pl/t5/Telewizja/Lista-kana%C5%82%C3%B3w-Orange-telewizja-satelitarna/td-p/135605).

### Aktualizacja IPTV i kamer (14.12.2026)

We wszystkich trzech wariantach wprowadzono 49 przebudowanych bukietów IPTV (3 619 pozycji) oraz 18 bukietów kamer (1 282 pozycje). Bukiet „AIO - Radio lokalne” pozostał bez zmian. Zachowano dzisiejsze dane satelitarne oraz kolejność bukietów satelitarnych. Z nazw wyświetlanych list usunięto dopisek „AIO Panel”; identyfikatory i adresy ZIP są bez zmian. Liczby oznaczają wpisy w paczkach, nie potwierdzoną dostępność wszystkich strumieni.

Na tunerze szczegóły ostatniego wydania znajdziesz w bukiecie **AIO - Aktualne zmiany**.
