"""Offline regression tests for the source importer (synthetic archives only)."""
import hashlib
import pathlib
import tempfile
import unittest
import zipfile
from unittest.mock import patch

import import_source


class ImportTests(unittest.TestCase):
    REQUIRED = {'go.mod': b'module fixture', 'main.go': b'package main',
                'index.html': b'fixture', '.github/workflows/ci.yml': b'name: fixture'}

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = pathlib.Path(self.tmp.name)
        self.archive = self.root / 'fixture.zip'
        self.destination = self.root / 'imported'

    def make_archive(self, files=None):
        files = self.REQUIRED if files is None else files
        with zipfile.ZipFile(self.archive, 'w', compression=zipfile.ZIP_STORED) as z:
            for name, data in files.items():
                z.writestr(name, data)
        return len(files)

    def run_import(self, count):
        digest = hashlib.sha256(self.archive.read_bytes()).hexdigest()
        with patch.dict(import_source.APPROVED, {self.archive.name: (digest, count)}, clear=True):
            import_source.extract(self.archive, self.destination)

    def test_exact_bytes(self):
        self.run_import(self.make_archive())
        for name, data in self.REQUIRED.items():
            self.assertEqual((self.destination / name).read_bytes(), data)

    def test_unapproved_hash(self):
        self.make_archive()
        with patch.dict(import_source.APPROVED, {self.archive.name: ('0' * 64, 4)}, clear=True):
            with self.assertRaisesRegex(ValueError, 'SHA-256'):
                import_source.extract(self.archive, self.destination)
        self.assertFalse(self.destination.exists())

    def test_manifest_count(self):
        with self.assertRaisesRegex(ValueError, 'manifest'):
            self.run_import(self.make_archive() + 1)
        self.assertFalse(self.destination.exists())

    def test_missing_required(self):
        files = dict(self.REQUIRED)
        del files['main.go']
        with self.assertRaisesRegex(ValueError, 'required'):
            self.run_import(self.make_archive(files))
        self.assertFalse(self.destination.exists())

    def test_traversal_and_case_collision(self):
        for bad in ('../escape.go', 'MAIN.GO', 'nested/extra.go'):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    self.run_import(self.make_archive({**self.REQUIRED, bad: b'bad'}))
                self.assertFalse(self.destination.exists())
                self.assertFalse((self.root / 'escape.go').exists())

    def test_exact_required_filename_case(self):
        files = dict(self.REQUIRED)
        files['MAIN.go'] = files.pop('main.go')
        with self.assertRaisesRegex(ValueError, 'required'):
            self.run_import(self.make_archive(files))
        self.assertFalse(self.destination.exists())

    def test_nonportable_windows_names(self):
        for bad in ('CON.go', 'nul.py', 'LPT1.go', 'com².py',
                    'aux .go', 'bad?.go', 'bad|.py', 'bad\x01.go'):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(ValueError, 'unsafe'):
                    self.run_import(self.make_archive({**self.REQUIRED, bad: b'bad'}))
                self.assertFalse(self.destination.exists())

    def test_oversize_archive_read_is_bounded(self):
        self.archive.write_bytes(b'x' * 1_000_001)
        with self.assertRaisesRegex(ValueError, 'archive too large'):
            import_source.extract(self.archive, self.destination)
        self.assertFalse(self.destination.exists())

    def test_existing_destination_untouched(self):
        self.destination.mkdir()
        marker = self.destination / 'keep.txt'
        marker.write_text('keep', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'destination'):
            self.run_import(self.make_archive())
        self.assertEqual(marker.read_text(encoding='utf-8'), 'keep')

    def test_crc_failure_leaves_no_partial_destination(self):
        count = self.make_archive()
        raw = self.archive.read_bytes().replace(b'package main', b'package xxxx', 1)
        self.archive.write_bytes(raw)
        with self.assertRaises(zipfile.BadZipFile):
            self.run_import(count)
        self.assertFalse(self.destination.exists())

    def test_write_failure_allows_retry(self):
        count = self.make_archive()
        original = pathlib.Path.open

        def fail_second(path, *args, **kwargs):
            if path == self.destination / 'main.go' and args and args[0] == 'xb':
                raise OSError('synthetic disk failure')
            return original(path, *args, **kwargs)

        with patch.object(pathlib.Path, 'open', fail_second):
            with self.assertRaisesRegex(OSError, 'synthetic disk failure'):
                self.run_import(count)
        self.assertFalse(self.destination.exists())
        self.run_import(count)
        self.assertEqual((self.destination / 'main.go').read_bytes(), b'package main')


if __name__ == '__main__':
    unittest.main()
