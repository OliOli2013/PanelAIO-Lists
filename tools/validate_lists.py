"""Local and CI validation of the AIO Team channel list catalogue."""
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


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
        files.add(name)
    return len(files)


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

    # Live checks are opt-in, limited to the review branch for this release.
    import os
    if os.getenv('GITHUB_REF') == 'refs/heads/qa/aio-team-20261222':
        from check_hls import review
        review(ROOT)
