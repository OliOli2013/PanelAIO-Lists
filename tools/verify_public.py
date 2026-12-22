"""Check the menu and the exact binary links used by AIO Panel."""
import hashlib
import io
import json
import re
import subprocess
import zipfile

EXPECTED = {'polska_13e_aio_panel': ['https://github.com/OliOli2013/PanelAIO-Lists/raw/main/archives/Polska_13E_AIO_Panel.zip', '0181e70bee1e8cd7fef624f40c2158f6676bce6e8c60823fc8d167da1777a633'], 'polska_13e_19e_aio_panel': ['https://github.com/OliOli2013/PanelAIO-Lists/raw/main/archives/Polska_13E_19E_AIO_Panel.zip', '5b25fa178b40f5aeaec8e947ebff07f02619ca66ab93c75da48dd0bec123068e'], 'polska_13e_19e_16e_23e_aio_panel': ['https://github.com/OliOli2013/PanelAIO-Lists/raw/main/archives/Polska_13E_19E_16E_23E_AIO_Panel.zip', 'ddd44dd4a51a61273f0f62e111ebb9766782b9bfc11d3a34823928e757e10d46']}
CATALOG = "https://raw.githubusercontent.com/OliOli2013/PanelAIO-Lists/main/manifest.json"

def fetch(url):
    return subprocess.check_output(["wget", "-q", "-4", "-U", "Enigma2-AIO-Panel", "-T", "20", "-t", "2", "-O", "-", url], timeout=55)

def verify():
    live = {e['id']:e for e in json.loads(fetch(CATALOG)) if e.get('id') in EXPECTED}
    problems = []
    for key, (url, digest) in EXPECTED.items():
        match = live.get(key, {}).get('url') == url
        print('CATALOG', key, live.get(key, {}).get('version'), 'match', match, flush=True)
        if not match:
            problems.append(key + ' manifest')
        data = fetch(url)
        checksum = hashlib.sha256(data).hexdigest()
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            assert archive.testzip() is None
            index = archive.read('etc/enigma2/bouquets.tv').decode()
            infos = []
            for name in re.findall('FROM BOUQUET "([^"/]+)"',index):
                if not name.startswith(('userbouquet.polska13e_info', 'userbouquet.aio_zmiany_')):
                    continue
                notes = archive.read('etc/enigma2/'+name).decode('utf-8-sig').splitlines()
                infos.append((name,notes[0],sum(line.startswith('#DESCRIPTION ') for line in notes)))
        print('DOWNLOADED', key, len(data), checksum, 'match', checksum==digest, infos, flush=True)
        if checksum!=digest or len(infos)!=1 or '22.12.2026' not in infos[0][1]:
            problems.append(key+' archive')
    if problems:
        raise RuntimeError('Check again: '+str(problems))
    print('OK: 3 AIO Team archives match catalogue, checksums and titles')
