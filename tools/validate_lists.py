"""Local and CI validation of the AIO Team channel list catalogue."""
from datetime import datetime
import json
from pathlib import Path
import re
from urllib.parse import unquote, unquote_to_bytes, urlsplit
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
# Marker-only bouquets cannot be paged with the ordinary up/down keys.
# The target skin shows roughly 18 rows. Leave two rows clear.
AIO_MAX_ROWS = 16
AIO_MAX_LABEL = 46


def validate(entries):
    seen = set()
    files = set()
    for entry in entries:
        key = (entry.get('id') or entry.get('bouquet_id') or '').strip().casefold()
        if not key or key in seen:
            raise ValueError('Missing or duplicated list ID: ' + key)
        seen.add(key)
        url = urlsplit(entry['url'])
        if url.scheme != 'https' or not url.hostname:
            raise ValueError('Invalid URL for ' + key)
        if entry.get('type') == 'BOUQUET':
            continue
        name = unquote(url.path.split('/')[-1])
        if (url.hostname not in ('github.com', 'raw.githubusercontent.com')
                or not re.fullmatch(r'/OliOli2013/PanelAIO-Lists/(raw/)?(refs/heads/)?main/archives/[^/]+', url.path)
                or name != Path(name).name or not name.endswith('.zip')
                or name in files or not (ROOT/'archives'/name).is_file()):
            raise ValueError('Missing, duplicate or invalid ZIP: ' + name)
        check_aio_info(ROOT/'archives'/name, entry)
        files.add(name)
    return len(files)


def check_dvb_references(data, member, archive):
    """Reject short recording paths that crash older Enigma2 builds."""
    for number, line in enumerate(data.splitlines(), 1):
        if not line.startswith((b'#SERVICE 1:0:', b'#SERVICE: 1:0:')):
            continue
        # Enigma2 reads ten fields, then a path and an optional display name.
        # An extra field before the trailing zeros can turn the path into "0".
        fields = line.split(None, 1)[1].split(b':', 10)
        if len(fields) != 11:
            raise ValueError(f'{archive.name} {member}:{number} incomplete DVB reference')
        path = fields[10].partition(b':')[0]
        if len(unquote_to_bytes(path)) == 1:
            raise ValueError(f'{archive.name} {member}:{number} one-byte DVB path')


def check_aio_info(archive, entry):
    """Check DVB entries in every linked list and the change log in AIO Team lists."""
    variant = re.fullmatch(r'polska_(13e(?:_19e(?:_16e_23e)?)?)_aio_panel', entry.get('id', ''))
    with ZipFile(archive) as z:
        candidates = []
        for member in z.infolist():
            if not member.filename.endswith(('.tv', '.radio')):
                continue
            data = z.read(member)
            check_dvb_references(data, member.filename, archive)
            if member.filename.endswith('.tv') and data[:256].lstrip().startswith(b'#NAME AIO - Aktualne zmiany'):
                candidates.append(member.filename)

        if not variant:
            return
        issued = datetime.strptime(entry['version'], '%Y-%m-%d')
        date = issued.strftime('%d.%m.%Y')
        file = 'userbouquet.aio_zmiany_%s_%s.tv' % (variant[1], issued.strftime('%Y%m%d'))
        prefix = 'etc/enigma2/'
        index = z.read(prefix + 'bouquets.tv').decode('utf-8')
        refs = re.findall(r'FROM BOUQUET "([^"]+)"', index, re.I)
        if candidates != [prefix + file] or refs.count(file) != 1:
            raise ValueError('Missing, duplicate or unlinked AIO change log in ' + archive.name)
        rows = z.read(prefix + file).decode('utf-8').splitlines()
    if (len(rows) < 5 or len(rows) % 2 != 1
            or rows[0] != '#NAME AIO - Aktualne zmiany (' + date + ')'
            or rows[2] != '#DESCRIPTION ' + entry['name'] + ' - ' + date):
        raise ValueError('Incorrect date, variant or empty change log in ' + archive.name)
    if len(rows[2::2]) > AIO_MAX_ROWS:
        raise ValueError('AIO change log exceeds one page in ' + archive.name)
    for service, description in zip(rows[1::2], rows[2::2]):
        marker, sep, label = service.partition('::')
        if (not marker.startswith('#SERVICE 1:64:') or not sep or not label.strip()
                or len(label) > AIO_MAX_LABEL or '•' in label or not label.isprintable()
                or description != '#DESCRIPTION ' + label):
            raise ValueError('Invalid AIO change log marker in ' + archive.name)


def check_archive(archive):
    with ZipFile(archive) as z:
        bad = z.testzip()
        if bad:
            raise ValueError('CRC failure: %s in %s' % (bad, archive))
        names = {Path(n).name:n for n in z.namelist()}
        if 'bouquets.tv' not in names or not ('lamedb' in names or 'lamedb5' in names):
            raise ValueError('Incomplete list: ' + archive.name)
        for index in ('bouquets.tv', 'bouquets.radio'):
            if index not in names:
                continue
            content = z.read(names[index]).decode('utf-8', 'replace')
            for item in re.findall(r'FROM BOUQUET "([^"]+)"', content, re.I):
                if item not in names:
                    raise ValueError('Missing %s in %s' % (item, archive))


if __name__ == '__main__':
    entries = json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    number = validate(entries)
    archives = sorted((ROOT/'archives').glob('*.zip'))
    for archive in archives:
        check_archive(archive)
    print('OK: %d entries, %d linked ZIPs, %d verified archives' % (len(entries), number, len(archives)))
