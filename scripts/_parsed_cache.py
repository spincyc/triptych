"""Parsed sources kept on disk, keyed by the exact bytes they were parsed from.

The commentary index is some 90 MB of YAML. Parsing it costs about twenty seconds
of processor time, and every command and every test process used to pay that again.
The parsed form loads about forty times faster and, because repeated text is stored
once, takes less memory. ``Records`` does the same for the TOML source records.

What it promises:

- The source file is read in full on every call. The key is a digest of those bytes,
  so a changed file is always parsed again; a date, a size or a path proves nothing.
- The key also covers the parser, its version and Python's, so an upgrade starts afresh.
- Every call returns new objects. A caller may change what it is given.
- The cache is only a shortcut. A missing, damaged or unwritable cache means that the
  file is parsed as before, and a damaged entry can create nothing but plain values
  and dates.

The cache lives in ``build/parsed-cache`` and may be deleted at any time.
``TRIPTYCH_PARSED_CACHE=off`` turns it off; any other value names another directory.
``TRIPTYCH_YAML_CACHE=0``, which turns off the calendars' cache, turns this one off too.
The calendars keep their own (``_calendars.read_yaml``) because theirs trusts a file's
date and size, and the Catena reads every byte before it trusts anything.
"""

from __future__ import annotations

import hashlib
import io
import os
import pickle
import queue
import sqlite3
import sys
import tempfile
import threading
import tomllib
import zlib
from collections import deque
from collections.abc import Iterable, Iterator, Mapping
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

FORMAT = b"triptych-parsed-yaml/v1\n"
# A smaller file parses in a few milliseconds and is not worth an entry.
SMALLEST = 32 * 1024
_DATES = {("datetime", name) for name in ("date", "datetime", "timedelta", "timezone")}


class _Plain(pickle.Unpickler):
    """Rebuild plain values and dates, and refuse to import anything else."""

    def find_class(self, module: str, name: str) -> Any:
        if (module, name) in _DATES:
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"{module}.{name} has no place in parsed YAML")


def _directory(root: Path) -> Path | None:
    said = os.environ.get("TRIPTYCH_PARSED_CACHE", "")
    if said.lower() in {"off", "0", "no"} or os.environ.get("TRIPTYCH_YAML_CACHE") == "0":
        return None
    return Path(said) if said else Path(root) / "build" / "parsed-cache"


def _shared(value: Any, seen: dict[str, str], done: dict[int, Any]) -> Any:
    """The same value with each distinct string held once; YAML aliases stay aliases."""
    kind = type(value)
    if kind is str:
        return seen.setdefault(value, value)
    if kind is not list and kind is not dict:
        return value
    held = done.get(id(value))
    if held is not None:
        return held
    if kind is list:
        done[id(value)] = out = []
        out.extend(_shared(one, seen, done) for one in value)
        return out
    done[id(value)] = out = {}
    for key, one in value.items():
        out[seen.setdefault(key, key) if type(key) is str else key] = _shared(one, seen, done)
    return out


def _parse(body: bytes, yaml_mod: Any, loader: Any) -> Any:
    return yaml_mod.load(body.decode("utf-8"), Loader=loader)


def load_yaml(path: Path, root: Path, yaml_mod: Any) -> Any:
    """Parse ``path`` as YAML, or take the result kept for exactly these bytes."""
    loader = getattr(yaml_mod, "CSafeLoader", yaml_mod.SafeLoader)
    body = Path(path).read_bytes()
    where = _directory(root) if len(body) >= SMALLEST else None
    if where is None:
        return _parse(body, yaml_mod, loader)
    maker = f"{loader.__name__} {getattr(yaml_mod, '__version__', '?')} {sys.version_info[:3]}\n"
    digest = hashlib.sha256(FORMAT + maker.encode() + body).hexdigest()
    # The path only names the entry, so that a new version of a file replaces the old one.
    place = hashlib.sha256(os.fsencode(os.path.abspath(path))).hexdigest()[:16]
    entry, seal = where / f"{place}.pickle", FORMAT + digest.encode() + b"\n"
    try:
        with entry.open("rb") as handle:
            if handle.read(len(seal)) == seal:
                return _Plain(handle).load()
    except (OSError, pickle.UnpicklingError, EOFError, AttributeError, ImportError,
            IndexError, KeyError, TypeError, ValueError, MemoryError):
        pass
    parsed = _shared(_parse(body, yaml_mod, loader), {}, {})
    del body
    held = io.BytesIO()
    try:
        pickle.Pickler(held, protocol=5).dump(parsed)
        held.seek(0)
        _Plain(held).load()  # an entry that could not be read back is not written
        where.mkdir(parents=True, exist_ok=True)
        number, name = tempfile.mkstemp(dir=where, prefix=".new-")
        try:
            with os.fdopen(number, "wb") as handle:
                handle.write(seal)
                handle.write(held.getbuffer())
            os.replace(name, entry)
        except BaseException:
            os.unlink(name)
            raise
    except (OSError, pickle.PicklingError, pickle.UnpicklingError, TypeError,
            AttributeError, RecursionError):
        pass
    return parsed


# ---------------------------------------------------------------------------
# Source records
# ---------------------------------------------------------------------------

# Past this size nothing more is added; delete the directory to start again.
LARGEST = 3 * 1024 ** 3
FIND = "SELECT id, value FROM body WHERE id = (SELECT id FROM place WHERE key = ?)"

# A source tree of a hundred thousand small files is read one slow answer at a time
# unless several are asked for at once. The threads only wait for the disk.
READERS = 12
AHEAD = 96


def _body(path: str) -> bytes | OSError:
    try:
        with open(path, "rb") as handle:
            return handle.read()
    except OSError as error:
        return error


def read_ahead(paths: Iterable[Any]) -> Iterator[tuple[Any, bytes | OSError]]:
    """Each path with its bytes, or the error, in the order given; few are held at once."""
    waiting: deque = deque()
    with ThreadPoolExecutor(READERS) as pool:
        for path in paths:
            waiting.append((path, pool.submit(_body, path)))
            if len(waiting) >= AHEAD:
                first, body = waiting.popleft()
                yield first, body.result()
        while waiting:
            first, body = waiting.popleft()
            yield first, body.result()


class Warmer:
    """Has the system read the rest of a directory once a reader has shown it wants it.

    A caller that asks for passages by name, one after another, waits for the disk each
    time. After ``ENOUGH`` files from one directory, the others are read in the background
    and dropped, so that they are in the system's file cache when they are asked for.
    Nothing is kept here, and the threads never delay the end of the program.
    """

    ENOUGH = 16

    def __init__(self):
        self._pid, self._asked, self._work = 0, {}, None

    def asked(self, directory: str) -> None:
        if self._pid != os.getpid():
            self._pid, self._asked, self._work = os.getpid(), {}, None
        count = self._asked[directory] = self._asked.get(directory, 0) + 1
        if count != self.ENOUGH:
            return
        if self._work is None:
            self._work = queue.SimpleQueue()
            for _ in range(READERS):
                threading.Thread(target=self._read, args=(self._work,), daemon=True).start()
        try:
            names = os.listdir(directory)
        except OSError:
            return
        for start in range(0, len(names), 32):
            self._work.put((directory, names[start:start + 32]))

    @staticmethod
    def _read(work) -> None:
        while True:
            directory, names = work.get()
            for name in names:
                _body(os.path.join(directory, name))


class Records:
    """Parsed TOML records in one SQLite file that every process shares.

    There are some hundred thousand passage records. Reading one from here takes a
    fraction of the time that parsing it does, and the pages belong to the system's
    file cache, so ten jobs do not hold ten copies. ``load`` reads the source file and
    looks up exactly those bytes; ``again`` returns a record already loaded in this
    process without keeping it in memory meanwhile. Anything that goes wrong here means
    only that the record is parsed again.

    The records are compressed and stand in the order they were first read, apart from
    the table that finds them. Kept under their digests, neighbours in a book were
    scattered over the file, and a job on a cold disk waited four times as long for them.
    """

    FILE = "records-v2.sqlite"

    def __init__(self, root: Path):
        self._where, self._lock = _directory(root), threading.Lock()
        self._pid, self._link, self._full, self._new = 0, None, False, {}
        self._maker = f"triptych-parsed-toml/v1 {sys.version_info[:3]}\n".encode()

    def _open(self):
        if self._pid != os.getpid():  # a connection may not cross a fork
            self._pid, self._link, self._new = os.getpid(), None, {}
            link = None
            if self._where is not None:
                try:
                    self._where.mkdir(parents=True, exist_ok=True)
                    place = self._where / self.FILE
                    link = sqlite3.connect(place, timeout=2, isolation_level=None, check_same_thread=False)
                    link.execute("PRAGMA page_size=16384")
                    link.execute("PRAGMA journal_mode=WAL")
                    link.execute("PRAGMA synchronous=OFF")
                    link.execute("PRAGMA mmap_size=0")  # a mapped cache counts in full against every job
                    link.execute("CREATE TABLE IF NOT EXISTS body (id INTEGER PRIMARY KEY, value BLOB)")
                    link.execute("CREATE TABLE IF NOT EXISTS place (key BLOB PRIMARY KEY, id INTEGER) WITHOUT ROWID")
                    self._link, self._full = link, place.stat().st_size > LARGEST
                except (OSError, sqlite3.Error):
                    if link is not None:
                        link.close()
        return self._link

    def _flush(self) -> None:
        fresh, self._new = self._new, {}
        if fresh and self._link is not None and not self._full:
            try:
                self._link.execute("BEGIN IMMEDIATE")
                for key, value in fresh.items():
                    held = self._link.execute(FIND, (key,)).fetchone()
                    if held is None:
                        new = self._link.execute("INSERT INTO body (value) VALUES (?)", (value,)).lastrowid
                        self._link.execute("INSERT OR REPLACE INTO place VALUES (?, ?)", (key, new))
                    elif held[1] != value:  # it was damaged, or it would not have been parsed again
                        self._link.execute("UPDATE body SET value = ? WHERE id = ?", (value, held[0]))
                self._link.execute("COMMIT")
            except sqlite3.Error:
                try:
                    self._link.execute("ROLLBACK")
                except sqlite3.Error:
                    pass

    def flush(self) -> None:
        with self._lock:
            if self._pid == os.getpid():
                self._flush()

    def close(self) -> None:
        """Write what is waiting and let go of the file; the next use opens it again."""
        self.flush()
        with self._lock:
            if self._pid == os.getpid() and self._link is not None:
                self._link.close()
            self._pid = 0

    def holds(self) -> int:
        """How many records are kept, for a caller that has a faster way when there are none."""
        with self._lock:
            link = self._open()
            try:
                return link.execute("SELECT count(*) FROM place").fetchone()[0] if link is not None else 0
            except sqlite3.Error:
                return 0

    def again(self, key: bytes | None) -> Any:
        """The record kept under ``key``, as new objects, or None."""
        if key is None:
            return None
        with self._lock:
            link = self._open()
            held = self._new.get(key)
            if held is None and link is not None:
                try:
                    row = link.execute(FIND, (key,)).fetchone()
                    held = row[1] if row else None
                except sqlite3.Error:
                    held = None
        if held is None:
            return None
        try:
            found = _Plain(io.BytesIO(zlib.decompress(held))).load()
        except Exception:  # noqa: BLE001 - whatever a damaged entry raises, the source is parsed
            return None
        return found if isinstance(found, dict) else None

    def load(self, path: str, body: bytes | OSError | None = None) -> tuple[dict[str, Any] | None, bytes | None]:
        """The record at ``path`` and the key for ``again``; None if it is not valid TOML.

        ``body`` is what ``read_ahead`` has just read there.
        """
        try:
            body = _body(path) if body is None else body
            if isinstance(body, OSError):
                raise body
            return self.parse(body)
        except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError):
            return None, None

    def parse(self, body: bytes) -> tuple[dict[str, Any], bytes | None]:
        """The record in these bytes and its key; what is wrong with them is raised."""
        key = hashlib.sha256(self._maker + body).digest()
        found = self.again(key)
        if found is not None:
            return found, key
        found = tomllib.loads(body.decode("utf-8"))
        with self._lock:
            if self._open() is None or self._full:
                return found, None
            self._new[key] = zlib.compress(pickle.dumps(found, protocol=5), 1)
            if len(self._new) >= 256:
                self._flush()
        return found, key


class Remembered(Mapping):
    """Records by identity, holding the most recent and fetching the others again.

    A reader must not change a record it is given: the change would be lost.
    """

    RECENT = 512

    def __init__(self, records: Records):
        self._records, self._places, self._recent = records, {}, {}

    def put(self, name: str, data: dict[str, Any], path: str, key: bytes | None) -> None:
        self._places[name] = (path, key)
        self._hold(name, data)

    def _hold(self, name: str, data: dict[str, Any]) -> None:
        while len(self._recent) >= self.RECENT:
            del self._recent[next(iter(self._recent))]
        self._recent[name] = data

    def __getitem__(self, name: str) -> dict[str, Any]:
        found = self._recent.get(name)
        if found is None:
            path, key = self._places[name]
            found = self._records.again(key) or self._records.load(path)[0]
            if found is None or found.get("id") != name:
                raise ValueError(f"{path}: changed while it was being read")
            self._hold(name, found)
        return found

    def __contains__(self, name: object) -> bool:
        return name in self._places

    def __iter__(self):
        return iter(self._places)

    def __len__(self) -> int:
        return len(self._places)
