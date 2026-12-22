"""Check the menu and the exact binary links used by AIO Panel."""
import hashlib
import io
import json
import re
import subprocess
import time
import zipfile

EXPECTED = {'polska_13e_aio_panel': ['https://raw.githubusercontent.com/OliOli2013/PanelAIO-Lists/refs/heads/main/archives/Polska_13E_AIO_Panel.zip', 'a53d471aa2ee85659dad831fac16ab1e7fe6ba8f6cb0758de8bc596b2f032bf9'], 'polska_13e_19e_aio_panel': ['https://raw.githubusercontent.com/OliOli2013/PanelAIO-Lists/refs/heads/main/archives/Polska_13E_19E_AIO_Panel.zip', 'f8e3c2c95c34b32ae5aa50eab37fd245e1ac20b6753bea94949daa7281e3c28f'], 'polska_13e_19e_16e_23e_aio_panel': ['https://raw.githubusercontent.com/OliOli2013/PanelAIO-Lists/refs/heads/main/archives/Polska_13E_19E_16E_23E_AIO_Panel.zip', '296b2ab08bfc57ee8cf68f9a34349d4a34ba183b9d03ba52b4db6c422e1fc4b1']}
CATALOG = "https://raw.githubusercontent.com/OliOli2013/PanelAIO-Lists/main/manifest.json"

def fetch(url):
    return subprocess.check_output(["wget", "-q", "-4", "-U", "Enigma2-AIO-Panel", "-T", "20", "-t", "2", "-O", "-", url], timeout=55)

def verified_download(url, digest):
    for delay in (0, 20, 45, 70, 90, 90):
        if delay:
            time.sleep(delay)
        data = fetch(url)
        if hashlib.sha256(data).hexdigest() == digest:
            return data
        print("Public ZIP not current yet", url.rsplit('/',1)[1], len(data), flush=True)
    return data


def verify():
    live = {e['id']:e for e in json.loads(fetch(CATALOG)) if e.get('id') in EXPECTED}
    problems = []
    for key, (url, digest) in EXPECTED.items():
        match = live.get(key, {}).get('url') == url
        print('CATALOG', key, live.get(key, {}).get('version'), 'match', match, flush=True)
        if not match:
            problems.append(key + ' manifest')
        data = verified_download(url, digest)
        checksum = hashlib.sha256(data).hexdigest()
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            assert archive.testzip() is None
            index = archive.read('etc/enigma2/bouquets.tv').decode()
            infos = []
            for name in re.findall('FROM BOUQUET "([^"/]+)"',index):
                if not name.startswith(('userbouquet.polska13e_info', 'userbouquet.aio_zmiany_')):
                    continue
                notes = archive.read('etc/enigma2/'+name).decode('utf-8-sig').splitlines()
                labels = [line[13:] for line in notes if line.startswith('#DESCRIPTION ')]
                assert labels[0] == live[key]['name']+' - 22.12.2026'
                assert all('•' not in s and len(s)<=46 and s.isprintable() for s in labels)
                assert len(labels) == (16 if '16e' in key else 15 if '19e' in key else 14)
                infos.append((name,notes[0],len(labels)))
        print('DOWNLOADED', key, len(data), checksum, 'match', checksum==digest, infos, flush=True)
        if checksum!=digest or len(infos)!=1 or '22.12.2026' not in infos[0][1]:
            problems.append(key+' archive')
    if problems:
        raise RuntimeError('Check again: '+str(problems))
    print('OK: 3 AIO Team archives match catalogue, checksums, titles and expanded summaries (14/15/16)')
