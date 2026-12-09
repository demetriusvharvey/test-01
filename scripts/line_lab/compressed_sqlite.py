"""Lossless storage for growing SQLite archives; no rows are rewritten."""
from contextlib import contextmanager
import gzip
import hashlib
import shutil
import sqlite3
from pathlib import Path


def _digest(stream):
    result = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1024 * 1024), b''):
        result.update(chunk)
    return result.digest()


@contextmanager
def archive_database(path, compress_at=80 * 1024 * 1024):
    """Restore compressed archives atomically and verify bytes before packing.

    Small existing archives stay ordinary SQLite files. Once compressed, an
    archive remains compressed between runs. SQLite constraints and transactions
    operate on the original bytes, including all immutable-history triggers.
    """
    path = Path(path)
    packed = path.with_suffix(path.suffix + '.gz')
    temporary = path.with_suffix(path.suffix + '.tmp')
    if packed.exists() and not path.exists():
        try:
            with gzip.open(packed, 'rb') as source, temporary.open('wb') as target:
                shutil.copyfileobj(source, target)
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)
    db = sqlite3.connect(path)
    try:
        with db:
            yield db
    finally:
        db.close()
    if packed.exists() or path.stat().st_size >= compress_at:
        try:
            with path.open('rb') as source:
                original = _digest(source)
                source.seek(0)
                with temporary.open('wb') as target:
                    with gzip.GzipFile(filename='', mode='wb', fileobj=target, mtime=0) as compressed:
                        shutil.copyfileobj(source, compressed)
            with gzip.open(temporary, 'rb') as source:
                if _digest(source) != original:
                    raise ValueError('archive compression changed database bytes')
            temporary.replace(packed)
            path.unlink()
        finally:
            temporary.unlink(missing_ok=True)
