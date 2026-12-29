# AIO Channel Database v1

Wspólny katalog do odczytu dla wtyczek AIO. Standardowe archiwa z listami i plik manifest.json pozostają osobne. Zmiany w bazie nie instalują kanałów na tunerze.

* [Statystyki](v1/index.json) i [lista bukietów](v1/bouquets.json). Każdy bukiet ma osobną nazwę pliku, liczbę pozycji i SHA-256. Zakresy krajowe i językowe mogą się pokrywać.
* [Indeks](v1/channels.tsv.gz) zawiera po jednym rekordzie na linię UTF-8. Pole przed tabulatorem przechowuje identyfikator stacji i klucze nazw rozdzielone znakiem |. Drugie pole to JSON stacji. [Klient](client/aio_channels.py) czyta strumieniowo, przechowuje dopasowane wiersze i odrzuca wieloznaczne nazwy. Warianty regionalne pozostają rozdzielone. Kopia w katalogu tymczasowym jest ważna dobę, przy problemie z siecią do siedmiu dni. Odczyt należy wykonywać w wątku roboczym.
* [Wybór list](v1/playlists.json) zawiera katalog krajów, języków i kategorii do ręcznego otwarcia w odtwarzaczu. Osobne bukiety instalacyjne są węższym wyborem. Generator dopuszcza playlisty HLS HTTPS w domenie przypisanej stacji, bez parametrów zapytania, specjalnych nagłówków i oznaczeń ograniczonego czasu lub regionu. Wyklucza stacje zamknięte, zablokowane i z oznaczeniem dla dorosłych. To filtry danych, nie test odbioru, praw do dystrybucji ani poprawności grafiki.

## Program TV w sieci lokalnej

[aio-pl.channels.xml](v1/aio-pl.channels.xml) jest konfiguracją dla grabbera, nie ramówką. Obejmuje 16 oddziałów TVP3 i 6 stacji HD o odrębnych identyfikatorach AIO. Nie podmieniaj emisji SD za HD, nie zapisuj do lamedb. Po skonfigurowaniu [narzędzia EPG](https://github.com/iptv-org/epg) na komputerze z dostępem do serwisu w Polsce uruchom w katalogu tego narzędzia, podając ścieżkę do pobranej konfiguracji:

```sh
npm run grab --- --channels=/sciezka/aio-pl.channels.xml --output=guide.xml --days=2 --gzip
```

Sprawdź, czy w wyniku są aktualne audycje dla wybranych stacji. W Simple IPTV EPG wprowadź adres pliku guide.xml lub guide.xml.gz udostępnionego przez własny serwer. Konfiguracja nie gwarantuje obecności emisji u nadawcy. Nie wysyłaj danych kont ani własnych list na serwer publiczny.

## Aktualizacja

Dane na podstawie [iptv-org/database](https://github.com/iptv-org/database), [api](https://github.com/iptv-org/api), [iptv](https://github.com/iptv-org/iptv) oraz konfiguracji [EPG](https://github.com/iptv-org/epg). Prawa do logotypów i transmisji pozostają u ich właścicieli. Aktualizacja jest oddzielona od paczek SAT. W razie błędu walidacji poprzednie pliki pozostają dostępne. Do odtworzenia z katalogu głównego repozytorium potrzebne są checkouty api i iptv z gałęzi gh-pages oraz epg z gałęzi master.

```sh
python3 -B database/tools/build.py --api ../api --iptv ../iptv --epg ../epg
python3 -B -m unittest discover -s database/tests -v
```
