"""Small HLS samples from the AIO Team public directory, no playback or credentials."""
import collections
import concurrent.futures
import hashlib
import ipaddress
import random
import socket
import ssl
import threading
import time
from urllib import error, parse, request
from zipfile import ZipFile

class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None

tls = ssl.create_default_context()
client = request.build_opener(NoRedirect, request.HTTPSHandler(context=tls), request.ProxyHandler({}))
locks = collections.defaultdict(lambda:threading.BoundedSemaphore(2))

def fetch(url, sample=False):
    for _ in range(5):
        p = parse.urlsplit(url)
        if p.scheme not in ('http','https') or not p.hostname or p.username is not None:
            raise ValueError()
        if not all(ipaddress.ip_address(a[4][0]).is_global for a in socket.getaddrinfo(p.hostname,p.port or 443,type=socket.SOCK_STREAM)):
            raise ValueError()
        headers = {'User-Agent':'AIO-Team/1.0 (Enigma2 playlist verification)', 'Accept-Encoding':'identity'}
        if sample:
            headers['Range'] = 'bytes=0-65535'
        with locks[p.hostname]:
            try:
                with client.open(request.Request(url,headers=headers),timeout=7) as r:
                    return url, r.read(65536 if sample else 196608)
            except error.HTTPError as e:
                if e.code not in (301,302,303,307,308) or not e.headers.get('Location'):
                    raise
                url = parse.urljoin(url, e.headers['Location'])
                e.close()
    raise ValueError()

samples = {}

def kind(data):
    if b'vide' in data and (b'avc1' in data or b'hev1' in data or b'hvc1' in data):
        return 'video'
    if data[4:8] in (b'styp',b'moof',b'ftyp',b'sidx',b'mdat'):
        return 'fmp4'
    if data[:1]==b'G' and data[188:189]==b'G':
        for offset in range(0,len(data)-188,188):
            packet=data[offset:offset+188]
            if packet[0]!=71 or not packet[1]&64 or not packet[3]&16:
                continue
            start=5+packet[4] if packet[3]&32 else 4
            if packet[start:start+3]==bytes([0,0,1]) and 224<=packet[start+3]<=239:
                return 'video'
        return 'ts'
    if data.startswith(bytes([31,139])):
        return 'gzip'
    if data.startswith(b'ID3'):
        return 'id3'
    if b'<html' in data[:2000].lower() or b'<!doctype' in data[:200].lower():
        return 'html'
    if data.startswith(b'{'):
        return 'json'
    if data.startswith(b'#EXTM3U'):
        return 'hls'
    if not data:
        return 'empty'
    return 'unknown'


def check(item):
    key, url = item
    prefix = ''
    try:
        for i in range(3):
            prefix = 'v' if i else ''
            url, raw = fetch(url)
            if kind(raw)=='gzip':
                import zlib
                raw = zlib.decompressobj(31).decompress(raw,196608)
            data = raw.decode('utf-8-sig','replace').strip()
            if not data.startswith('#EXTM3U'):
                reason = kind(raw)
                if 'not found' in data.lower() or '404 page' in data.lower() or 'no such stream' in data.lower():
                    reason = 'missing'
                elif 'html' in data.lower():
                    reason = 'webpage'
                elif not data:
                    reason = 'empty'
                return key, prefix + reason
            uris = [x.strip() for x in data.splitlines() if x.strip() and not x.strip().startswith('#')]
            if not uris:
                return key, prefix + 'empty'
            if '#EXTINF:' in data:
                if '#EXT-X-ENDLIST' in data:
                    return key, 'ended'
                prefix = 's'
                _, chunk = fetch(parse.urljoin(url,uris[-min(3,len(uris))]),True)
                if kind(chunk)=='fmp4' and '#EXT-X-MAP' in data:
                    import re
                    match=re.search(r'#EXT-X-MAP:URI="([^"]+)"',data)
                    if match:
                        _, init = fetch(parse.urljoin(url,match.group(1)),True)
                        chunk = init[:8192]+chunk
                if len(chunk) >= 376 and ((chunk[:1]==b'G' and chunk[188:189]==b'G') or chunk[:3]==b'ID3' or chunk[4:8] in (b'styp',b'moof',b'ftyp',b'sidx',b'mdat')):
                    digest = hashlib.sha256(chunk).digest()
                    if key in samples and samples[key] == digest:
                        return key, 'unchanged'
                    samples[key] = digest
                    return key,kind(chunk)
                if len(chunk)>=376 and not chunk.lstrip().startswith((b'<', b'{', b'#')):
                    return key,'bytes'
                return key,'sInvalid'
            url = parse.urljoin(url,uris[len(uris)//2])
        return key,'nested'
    except error.HTTPError as e:
        e.close()
        return key,prefix+str(e.code)
    except (error.URLError,OSError) as exc:
        exc = getattr(exc,'reason',exc)
        return key,prefix+('dns' if isinstance(exc,socket.gaierror) else 'tls' if isinstance(exc,ssl.SSLError) else 'net')
    except Exception:
        return key, prefix+'other'

def entries(root):
    with ZipFile(root/'archives'/'Polska_13E_AIO_Panel.zip') as archive:
        for name in sorted(archive.namelist()):
            if '/userbouquet.aio_iptv_' not in name or name.endswith(('_tvp.tv','_radio_lokalne.tv')):
                continue
            for line in archive.read(name).decode().splitlines():
                if line.startswith('#SERVICE 4097:') and 'http' in line:
                    yield parse.unquote(line.split(':',10)[10].split(':')[0])

def review(root):
    selection, *extra = (root/'tools'/'recheck.txt').read_text().splitlines()
    ids = set(map(int,selection.split()))
    urls = [url if i in ids else '' for i,url in enumerate(entries(root))] + extra
    print('HLS directory',len(urls),hashlib.sha256('\n'.join(urls).encode()).hexdigest(),flush=True)
    pending = [(i,url) for i,url in enumerate(urls) if url]
    for phase in ('first','repeat'):
        random.Random(22).shuffle(pending)
        by_status = collections.defaultdict(list)
        if not pending:
            break
        if phase=='repeat':
            time.sleep(26)
        start = time.monotonic()
        with concurrent.futures.ThreadPoolExecutor(22) as pool:
            jobs = [pool.submit(check,item) for item in pending]
            for i,job in enumerate(concurrent.futures.as_completed(jobs),1):
                key,status = job.result()
                by_status[status].append(key)
                if i%500==0:
                    print('HLS checked',i,int(time.monotonic()-start),flush=True)
        for status, keys in sorted(by_status.items()):
            keys.sort()
            for offset in range(0,len(keys),100):
                print('HLS',phase,status,','.join(map(str,keys[offset:offset+100])),flush=True)
        pending = [(i,urls[i]) for status,ids in by_status.items() if status in ('video','ts','fmp4','bytes') for i in ids if i >= 4901]
