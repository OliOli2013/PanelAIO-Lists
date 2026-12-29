"""Generate the v1 catalogue from iptv-org api and iptv gh-pages checkouts."""
import argparse
import collections
import gzip
import hashlib
import json
from pathlib import Path
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'client'))
from aio_channels import BASE, _key

SETS = {
    'pl': ('countries/pl', 'Polska'), 'pol': ('languages/pol', 'Po polsku'),
    'music': ('categories/music', 'Muzyka'), 'documentary': ('categories/documentary', 'Dokumentalne'),
    'news': ('categories/news', 'Informacje'), 'kids': ('categories/kids', 'Dla dzieci'),
    'europe': ('regions/eur', 'Europa'), 'world': ('index', 'Świat')}
SIX = {'13-ulica-hd-509':'AIO.13UlicaHD.pl', 'axn-hd-286':'AIO.AXNHD.pl',
       'cinemax2-hd-56':'AIO.Cinemax2HD.pl', 'nicktoons-hd-631':'AIO.NicktoonsHD.pl',
       'polsat-news-2-hd-671':'AIO.PolsatNews2HD.pl', 'sci-fi-hd-628':'AIO.SciFiHD.pl'}


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',', ':'), sort_keys=True)


def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n', encoding='utf8')


def https_host(url):
    if not url or len(url)>1800 or re.search(r'[\x00-\x20"<>|\\#]', url):
        return ''
    try:
        p = urllib.parse.urlsplit(url)
        host = p.hostname or ''
        if (p.scheme != 'https' or p.username is not None or not host or '.' not in host
                or p.port == 0 or not re.fullmatch(r'[a-z0-9.-]+\.[a-z]{2,}', host)
                or host.endswith(('.internal','.local','.test','.localhost'))):
            return ''
        return host
    except ValueError:
        return ''


def prepare(api):
    def read(key):
        return json.loads((api/(key+'.json')).read_text(encoding='utf8'))
    blocked = {item['channel'] for item in read('blocklist')}
    if not blocked:
        raise ValueError('Missing exclusions')
    channels = {x['id']:x for x in read('channels') if not x['is_nsfw'] and x['id'] not in blocked}
    feeds = collections.defaultdict(set)
    for x in read('feeds'):
        feeds[x['channel']].add(x['id'])
    logos = collections.defaultdict(list)
    for x in read('logos'):
        if x['in_use'] and https_host(x['url']) and x['format'] in ('PNG','WebP','JPEG','SVG'):
            score = (('PNG','WebP','JPEG','SVG').index(x['format']), -x['width'], x['url'])
            logos[x['channel'],x['feed']].append(score)
    def images(cid,feed=None):
        return list(dict.fromkeys(t[2] for t in sorted(logos[cid,feed])))[:4]
    local = read('locales/pl/channels')
    rows = {}
    for cid,ch in sorted(channels.items()):
        if re.search(r'[\s|@]',cid):
            raise ValueError(cid)
        alts = ch['alt_names'] + [local.get(cid+'/name')] + local.get(cid+'/alt_names',[])
        names = sorted({n for n in alts if n and n != ch['name']})
        variants = {f:images(cid,f) for f in sorted(feeds[cid])}
        base = images(cid)
        if not base and len(variants)==1:
            base = next(iter(variants.values()))
        rows[cid] = dict(id=cid, name=ch['name'], country=ch['country'], aliases=names,
                         logos=base, feeds=variants, closed=ch['closed'], replaced_by=ch['replaced_by'],
                         categories=ch['categories'])
    return rows,channels


def encode(rows):
    for cid,row in rows.items():
        keys = sorted({_key(label) for label in [row['name']]+row['aliases']} - {''})
        data = ('|'.join([cid.lower()]+keys)+'\t'+dump(row)+'\n').encode()
        if len(data)>65536:
            raise ValueError('Record too long: '+cid)
        yield data


def pick(playlist, channels):
    """Only direct HTTPS on the listed broadcaster website domain, no special headers."""
    current = None
    used = set()
    for line in playlist.read_text(encoding='utf8').splitlines():
        if line.startswith('#EXTINF:'):
            current = None
            if '[Geo-blocked]' in line or '[Not 24/7]' in line:
                continue
            attrs = dict(re.findall(r'([a-z-]+)="([^"]*)"',line))
            ref = attrs.get('tvg-id','')
            cid = ref.partition('@')[0]
            channel = channels.get(cid)
            if (not channel or channel['closed'] or ref in used or
                    not re.fullmatch(r'[A-Za-z0-9.\-_+]+(?:@[A-Za-z0-9.\-_+]+)?',ref)):
                continue
            website = channel['website'] or ''
            domain = https_host(re.sub('^http:', 'https:',website)).removeprefix('www.')
            label = line.rsplit('",',1)[-1].strip()
            if not domain or not label or len(label)>140 or not label.isprintable():
                continue
            logo = attrs.get('tvg-logo','')
            if not https_host(logo):
                logo = ''
            group = re.sub(r'[^A-Za-z0-9 ,;/-]', '',attrs.get('group-title',''))[:100]
            current = (domain, ref, '#EXTINF:-1 tvg-id="%s" tvg-logo="%s" group-title="%s",%s' % (ref,logo,group,label))
        elif current:
            domain, ref, info = current
            current = None
            host = https_host(line)
            if (not host or (host!=domain and not host.endswith('.'+domain)) or
                    '?' in line or not re.search(r'\.m3u8?$',line,re.I)):
                continue
            used.add(ref)
            yield info, line


def guide(path, out):
    channels = ET.Element('channels')
    seen = set()
    for row in ET.parse(path).getroot().findall('channel'):
        sid = row.get('site_id')
        xmlid = SIX.get(sid) or row.get('xmltv_id','')
        if not (sid in SIX or (xmlid.startswith('TVP3') and sid.startswith('tvp-3-') and sid!='tvp-3-172')):
            continue
        if row.get('lang')!='pl' or row.get('site')!='programtv.onet.pl' or xmlid in seen:
            raise ValueError(sid)
        seen.add(xmlid)
        ET.SubElement(channels,'channel',site=row.get('site'),site_id=sid,lang='pl',xmltv_id=xmlid).text=row.text
    if len(seen)!=22 or not set(SIX.values())<=seen:
        raise ValueError('Unexpected EPG edition change')
    ET.indent(channels)
    ET.ElementTree(channels).write(out/'aio-pl.channels.xml',encoding='utf-8',xml_declaration=True)


def build(api,iptv,epg,out):
    rows,channels = prepare(api)
    (out/'bouquets').mkdir(parents=True,exist_ok=True)
    raw = b''.join(encode(rows))
    compressed = gzip.compress(raw, compresslevel=9, mtime=0)
    if len(rows)<25000 or len(compressed)>6000000 or len(raw)>32000000:
        raise ValueError('Unexpected catalogue size')
    (out/'channels.tsv.gz').write_bytes(compressed)
    lists=[]
    for kind in ('countries','languages','categories'):
        metadata = json.loads((api/(kind+'.json')).read_text(encoding='utf8'))
        for x in sorted(metadata,key=lambda row:row['name']):
            code = (x.get('code') or x['id']).lower()
            if not re.fullmatch('[a-z0-9_-]+', code) or not (iptv/kind/(code+'.m3u')).is_file():
                continue
            lists.append(dict(kind=kind,code=code,name=x['name'],url='https://iptv-org.github.io/iptv/%s/%s.m3u'%(kind,code)))
    save(out/'playlists.json',lists)
    manifest=[]
    for code,(source,title) in SETS.items():
        entries=list(pick(iptv/(source+'.m3u'),channels))
        if not entries:
            raise ValueError('Empty bouquet: '+code)
        data = ('#EXTM3U\n'+''.join(a+'\n'+b+'\n' for a,b in entries)).encode()
        path='bouquets/'+code+'.m3u'
        (out/path).write_bytes(data)
        key='aio_world_'+code
        manifest.append(dict(id=key,bouquet_id='userbouquet.'+key+'.tv',name='AIO – IPTV '+title,
            author='AIO Team',type='M3U',url=BASE+path,count=len(entries),sha256=hashlib.sha256(data).hexdigest()))
    save(out/'bouquets.json', manifest)
    guide(epg/'sites/programtv.onet.pl/programtv.onet.pl.channels.xml',out)
    summary = dict(schema=1,channels=len(rows),with_logo=sum(bool(r['logos'] or any(r['feeds'].values())) for r in rows.values()),
                   poland=sum(r['country']=='PL' for r in rows.values()),playlists=len(lists),
                   bouquets={item['id']:item['count'] for item in manifest},sha256=hashlib.sha256(compressed).hexdigest())
    save(out/'index.json',summary)
    print(summary)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for arg in ('api','iptv','epg'):
        parser.add_argument('--'+arg,type=Path,required=True)
    parser.add_argument('--out',type=Path,default=ROOT/'v1')
    args=parser.parse_args()
    build(args.api,args.iptv,args.epg,args.out)
