# AIO TVP Live 1.0.0 (22.11.2026)

Oryginalny dodatek AIO Team do Enigma2 z Pythonem 3, odzyskany z poprzedniego wydania. Nie jest to nowe wydanie. Nasłuchuje wyłącznie na lokalnym adresie 127.0.0.1:17989. Po wybraniu pozycji z bukietu **AIO-IPTV TVP** prosi publiczny interfejs TVP VOD o aktualny adres HLS. Nie omija DRM, geoblokad ani ograniczeń uprawnień nadawcy.

- [IPK (OPKG)](packages/enigma2-plugin-extensions-aiotvplive_1.0.0_all.ipk) · [SHA-256](packages/enigma2-plugin-extensions-aiotvplive_1.0.0_all.ipk.sha256)
- [DEB (DPKG/APT)](packages/enigma2-plugin-extensions-aiotvplive_1.0.0_all.deb) · [SHA-256](packages/enigma2-plugin-extensions-aiotvplive_1.0.0_all.deb.sha256)
- [Oryginalny kod źródłowy](src/)

## Instalacja (FREE)

Skopiuj wybrany pakiet do /tmp na tunerze i zainstaluj przez menu lokalne lub terminal:

```sh
opkg install /tmp/enigma2-plugin-extensions-aiotvplive_1.0.0_all.ipk
```

albo na systemie z dpkg:

```sh
dpkg -i /tmp/enigma2-plugin-extensions-aiotvplive_1.0.0_all.deb
```

Uruchom ponownie GUI Enigma2. Dodatek uruchamia się w tle. Wybierz pozycję z bukietu AIO-IPTV TVP.

Wszystkie 42 identyfikatory odtworzonego bukietu znajdują się w katalogu obsługiwanym przez dodatek. Pakiety są dokładnymi kopiami wydania z listopada. Nie wykonano aktualnego testu odtwarzania na tunerze; dostępność kanałów i audycji zależy od nadawcy, systemu i połączenia internetowego.
