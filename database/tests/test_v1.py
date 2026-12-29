import gzip
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import sys
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'client'))
sys.path.insert(0,str(ROOT/'tools'))
import aio_channels as db
from build import SETS, SIX, pick

DATA=ROOT/'v1'

class TestDatabase(unittest.TestCase):
    def test_records(self):
        seen=set()
        info=json.loads((DATA/'index.json').read_text())
        archive=(DATA/'channels.tsv.gz').read_bytes()
        self.assertEqual(hashlib.sha256(archive).hexdigest(),info['sha256'])
        for line in gzip.decompress(archive).decode().split('\n')[:-1]:
            key,payload=line.split('\t',1)
            row=json.loads(payload)
            self.assertEqual(key.split('|')[0],row['id'].lower())
            self.assertNotIn(row['id'].lower(),seen)
            seen.add(row['id'].lower())
            self.assertTrue(all(u.startswith('https://') for u in row['logos']))
        self.assertEqual(len(seen),info['channels'])
        self.assertGreater(len(seen),25000)

    def test_lookup(self):
        with patch.object(db,'_read',lambda n,p,l:p((DATA/n).read_bytes())):
            idx=db.load_index(['TVP 3 Kielce','TVP3 Warszawa HD'],['TVP1.pl@SD'])
            self.assertEqual(idx.find('TVP 3 Kielce')['id'],'TVP3Kielce.pl')
            self.assertEqual(idx.find('','tvp3warszawa.PL@sd')['id'],'TVP3Warszawa.pl')
            self.assertIsNone(idx.find('TVP3 Kielce','TVP3Kielce.pl@WrongRegion'))
            self.assertIsNone(idx.find('TVP 3 Warszawa', country='DE'))
            self.assertGreater(len(db.playlists()),300)
        idx=db.Index()
        for code in ('PL','DE'):
            idx.add(dict(id='News.'+code, name='News', country=code, aliases=['News +'],logos=['a'],feeds={'Main':['b']}))
        self.assertIsNone(idx.find('News'))
        self.assertEqual(idx.find('News +',country='PL')['country'],'PL')
        self.assertEqual(idx.find('','news.de@main')['logos'],['b','a'])
        self.assertIsNone(idx.find('News 2'))

    def test_lists(self):
        manifest=json.loads((DATA/'bouquets.json').read_text())
        self.assertEqual(len(manifest),len(SETS))
        for row in manifest:
            code=row['id'].removeprefix('aio_world_')
            self.assertIn(code,SETS)
            self.assertEqual(row['url'],db.BASE+'bouquets/'+code+'.m3u')
            raw=(DATA/'bouquets'/(code+'.m3u')).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(),row['sha256'])
            lines=raw.decode().splitlines()
            self.assertEqual(lines[0],'#EXTM3U')
            self.assertEqual(len(lines),2*row['count']+1)
            self.assertTrue(all(u.startswith('https://') for u in lines[2::2]))
            ids=[re.match(r'^#EXTINF:-1 tvg-id="([^"]+)"',l)[1] for l in lines[1::2]]
            self.assertEqual(len(set(ids)),row['count'])
            self.assertGreater(len(ids),0)

    def test_guide(self):
        channels=ET.parse(DATA/'aio-pl.channels.xml').getroot()
        self.assertEqual(len({x.get('xmltv_id') for x in channels}),22)
        self.assertEqual({x.get('site_id') for x in channels if x.get('xmltv_id').startswith('AIO.')},set(SIX))

    def test_fail_safe(self):
        for url in ('http://example.org','https://127.0.0.1/x','https://[::1]/x','https://user@localhost/'):
            with self.assertRaises((ValueError, IOError)):
                db._public(url)
        with tempfile.TemporaryDirectory() as d:
            folder=Path(d)
            test=folder/'test.m3u'
            test.write_text(''.join('#EXTINF:-1 tvg-id="ABC.pl",Test\n'+u+'\n' for u in (
              'https://other.example.net/file.m3u8','https://example.org/file.m3u8?token=bogus',
              'http://example.org/file.m3u8','#EXTVLCOPT:foo\nhttps://example.org/file.m3u8')))
            self.assertFalse(list(pick(test,{'ABC.pl':dict(closed=None,website='https://example.org')})))
            with patch.object(db.tempfile,'gettempdir',return_value=d), patch.object(db,'_get',return_value=b'corrupt'):
                with self.assertRaises(IOError):
                    db.load_index(['TVP 3 Kielce'])
                self.assertFalse(list(folder.rglob('*.gz')))
