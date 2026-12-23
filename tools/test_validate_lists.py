"""Regression tests for the active Enigma2 catalogue. Run with unittest discover -s tools."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import validate_lists


class CatalogueCheck(unittest.TestCase):
    def validate(self, service, suffix='tv', key='other_author'):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'archives').mkdir()
            with ZipFile(root / 'archives' / 'example.zip', 'w') as archive:
                archive.writestr('etc/enigma2/bouquets.tv', '#NAME TV')
                archive.writestr('etc/enigma2/userbouquet.sample.' + suffix, '#NAME Example\n' + service)
            with patch.object(validate_lists, 'ROOT', root):
                return validate_lists.validate([{
                    'id': key, 'name': 'Example', 'version': '2026-12-23',
                    'url': 'https://raw.githubusercontent.com/OliOli2013/PanelAIO-Lists/main/archives/example.zip'
                }])

    def test_external_author_does_not_need_aio_change_log(self):
        self.assertEqual(self.validate('#SERVICE 1:0:1:11:12:13:820000:0:0:0:'), 1)

    def test_short_paths_in_tv_and_radio(self):
        for suffix in ('tv', 'radio'):
            for path in ('0', '%30'):
                with self.subTest(suffix=suffix, path=path):
                    with self.assertRaisesRegex(ValueError, 'one-byte DVB path'):
                        self.validate('#SERVICE 1:0:1:11:12:13:820000:0:0:0:' + path + ':', suffix)

    def test_incomplete_service(self):
        with self.assertRaisesRegex(ValueError, 'incomplete DVB reference'):
            self.validate('#SERVICE: 1:0:1:11:12')

    def test_aio_change_log_still_required(self):
        with self.assertRaisesRegex(ValueError, 'change log'):
            self.validate('#SERVICE 1:0:1:11:12:13:820000:0:0:0:', key='polska_13e_aio_panel')
