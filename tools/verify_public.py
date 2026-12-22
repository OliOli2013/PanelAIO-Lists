"""Check the menu and the exact binary links used by AIO Panel."""
import hashlib
import io
import json
import re
import subprocess
import zipfile

EXPECTED = {'polska_13e_aio_panel': ['https://raw.githubusercontent.com/OliOli2013/PanelAIO-Lists/refs/heads/main/archives/Polska_13E_AIO_Panel.zip', '08cf9cc93ad9dfde186cf6e228c486d10259d20c448073d5d039cb9c604b6b4c'], 'polska_13e_19e_aio_panel': ['https://raw.githubusercontent.com/OliOli2013/PanelAIO-Lists/refs/heads/main/archives/Polska_13E_19E_AIO_Panel.zip', '0a43a94ad5699d2f40fe66340200d5f64bae34d39dce1a675cb392f1cd41e5ac'], 'polska_13e_19e_16e_23e_aio_panel': ['https://raw.githubusercontent.com/OliOli2013/PanelAIO-Lists/refs/heads/main/archives/Polska_13E_19E_16E_23E_AIO_Panel.zip', 'f218f28f448c8caa756307f3718f8e2e1e442cb7258676581e565d9e78d1aa04']}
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
