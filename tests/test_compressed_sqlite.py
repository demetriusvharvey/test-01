import gzip
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest

from scripts.line_lab.compressed_sqlite import archive_database


class CompressedArchiveTests(unittest.TestCase):
    def test_roundtrip_preserves_bytes_rows_and_immutable_triggers(self):
        with TemporaryDirectory() as root:
            path = Path(root) / 'ledger.sqlite'
            with archive_database(path) as db:
                db.execute('CREATE TABLE forecasts (key TEXT PRIMARY KEY, payload TEXT)')
                db.execute("CREATE TRIGGER immutable BEFORE DELETE ON forecasts BEGIN SELECT RAISE(ABORT,'immutable'); END")
                db.execute('INSERT INTO forecasts VALUES (?, ?)', ('old', 'original forecast'))
            original = path.read_bytes()
            with archive_database(path, compress_at=1):
                pass
            self.assertFalse(path.exists())
            packed = path.with_suffix('.sqlite.gz')
            self.assertEqual(gzip.decompress(packed.read_bytes()), original)
            with archive_database(path) as db:
                self.assertEqual(db.execute('SELECT * FROM forecasts').fetchall(), [('old', 'original forecast')])
                with self.assertRaises(sqlite3.IntegrityError):
                    db.execute('DELETE FROM forecasts')
                db.execute('INSERT INTO forecasts VALUES (?, ?)', ('new', 'new forecast'))
            self.assertFalse(path.exists())
            with archive_database(path) as db:
                self.assertEqual(db.execute('SELECT COUNT(*) FROM forecasts').fetchone()[0], 2)

    def test_corrupt_compressed_archive_fails_without_creating_empty_database(self):
        with TemporaryDirectory() as root:
            path = Path(root) / 'ledger.sqlite'
            packed = path.with_suffix('.sqlite.gz')
            packed.write_bytes(b'corrupt')
            with self.assertRaises(OSError):
                with archive_database(path):
                    self.fail('must fail closed')
            self.assertFalse(path.exists())
            self.assertEqual(packed.read_bytes(), b'corrupt')
            self.assertFalse(path.with_suffix('.sqlite.tmp').exists())
