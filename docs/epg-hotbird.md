# AIO Team: korekta EPG na Hot Birdzie, 05.12.2026

We wszystkich trzech listach zmieniono te same 22 pozycje, bez przestawiania
kanałów, usuwania pozycji ani modyfikowania baz lamedb. Powtórzone pozycje
operatorskie są celowe. Wybrano referencje używane już w pakietach; poprawność
referencji w plikach nie potwierdza jeszcze obecności EIT ani piconu na tunerze.

| Bukiet | Pozycje (bez separatorów) |
| --- | --- |
| AIO - CANAL+ | 69 Cinemax 2 HD |
| AIO - Polsat Box | 20, 32, 56, 58, 59, 71, 82, 95, 106, 114, 118, 125, 126, 130, 156, 172, 177, 189, 194, 208 |
| AIO - Orange Polska | 64 Cinemax 2 HD |

Źródło parametrów: [odczyt SDT/NIT i zestawienie Polsat Box](https://www.mr-orbita.pl/tabele/cp/?range=n113)
oraz porównanie z pozostałymi aktywnymi pozycjami w listach AIO Team.
Wybrane referencje w razie kolejnej przebudowy bukietów (SID w hex):

| Stacja | SID | TSID/ONID (hex) |
| --- | --- | --- |
| Cinemax 2 HD | 0C26 | 1E78 / 71 |
| AXN HD | 0C25 | 1E78 / 71 |
| Polsat HD | 3391 | 3390 / 71 |
| Polsat News HD | 3399 | 3390 / 71 |
| Polsat News 2 HD | 3333 | 3390 / 71 |
| Polsat Play HD | 3392 | 3390 / 71 |
| Polsat Cafe HD | 3396 | 3390 / 71 |
| Polsat 2 HD | 339A | 3390 / 71 |
| Polsat Film HD | 33A8 | 3390 / 71 |
| Polsat News Polityka HD | 1CBE | 1CE8 / 71 |
| Disco Polo Music | 1C8C | 1CE8 / 71 |
| SciFi HD | 3E20 | 2EE0 / 13E |
| 13 Ulica HD | 3E26 | 2EE0 / 13E |
| Nicktoons HD | 000E | 1964 / 13E |
| HBO HD | 290E | 1EDC / 71 |

## Pozostałe zgłoszenia

- Dla Ciebie TV (CTV): CANAL+ 184, Polsat Box 216, Orange Polska 119 i Polskie FTA 22 mają tę samą, aktywną referencję. Belsat TV (Polskie FTA 24) też ma aktualny SID. Nie potwierdzono EIT na tych usługach.
- UHD/4K 2, 3 i 6: HotBird 4K1 (pokaz), Museum 4K i TravelXP 4K. Nie podstawiać programu z innej stacji lub innej wersji regionalnej.
- Polsat Box 185 i 218–222: PPV, test17011, dwie plansze Dla Abonentow, MTV Commercial i oznaczona jako dane usługa Polsat Sport HD (SID 3102). Zachowano pozycje i nie przypisano im cudzej ramówki.
- Test odbioru: po instalacji zobaczyć, czy wybrane stacje grają, pokazują picon i po przełączeniu na kanał mają program „teraz/następnie” oraz dalsze pozycje. Jeśli nie, odróżnić DVB EIT od dopasowania w EPGImport.

## Druga korekta po zdjęciach z tunera

W bukiecie CANAL+ cztery pozycje przełączono na główne referencje tego
samego programu. Inne warianty, w tym BBC Brit, który na zdjęciu już
pokazywał program, pozostały na swoich pozycjach.

| Pozycja | Kanał | Zmiana SID (hex) | TSID/ONID (hex) |
| --- | --- | --- | --- |
| 238 | BBC Brit | 07E6 → 07D6 | 22C4 / 13E |
| 240 | BBC Lifestyle HD | 07E5 → 07DB | 22C4 / 13E |
| 246 | Water Planet | 423D → 423E | 3DB8 / 13E |
| 247 | BBC CBeebies | 07E3 → 07D9 | 22C4 / 13E |

Pomiary: [12475 H](https://en.kingofsat.net/tp316) i
[11662 V](https://en.kingofsat.net/tp258). Dla CTV zdjęcie potwierdza prawidłowy
odbiór i picon przy pustym EPG. Dla tej emisji i dla Museum 4K oraz TravelXP
4K następna ścieżka to zweryfikowane źródło XMLTV, bez zmieniania referencji.
Status ramówki na tunerze wymaga ponownego testu.

### Opcjonalny import brakującej ramówki

[Dodatek AIO dla EPGImport](../extras/AIO_EPGImport_Hot_Bird.zip) przypisuje
ramówkę CTV i Biełsatu z [EPG.OVH](https://epg.ovh/), a Museum 4K i TravelXP 4K
z [Rytec Misc](https://github.com/oe-alliance/EPGImport-Sources/blob/main/rytec.sources.xml).
Bez ingerencji w listy i picony. Są to mapowania, nie kopia danych XMLTV.
Instrukcja w README.txt w ZIP. Cztery identyfikatory mają bieżące audycje
w pobranych źródłach w dniu 05.12.2026; test na tunerze pozostaje otwarty.
