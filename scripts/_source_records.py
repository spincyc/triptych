"""Registered source records on disk, each read when it is first asked for.

A tool consults a few hundred of the 173,000 source records. Decoding them all
cost every such process 1.8 GB and tens of processor seconds, so the library's
cache carries an index and a tool decodes only what it uses.
"""

from __future__ import annotations

from array import array
from collections.abc import Iterator, Mapping, MutableMapping
from hashlib import blake2b
from itertools import accumulate
from pathlib import Path
import copy
import os

_DIGEST_SIZE = 16


def _digest(line: bytes) -> bytes:
    return blake2b(line, digest_size=_DIGEST_SIZE).digest()


class Descriptor:
    """An open file, closed when the last mapping that reads it is gone."""

    def __init__(self, path: Path):
        self.number = os.open(path, os.O_RDONLY)

    def __del__(self) -> None:
        if hasattr(self, "number"):
            os.close(self.number)

    def read(self, length: int, start: int) -> bytes:
        return os.pread(self.number, length, start)


class RowIndex:
    """Where each row lies in a file of consecutive lines, and its digest."""

    def __init__(self) -> None:
        self.keys: list[str] = []
        self._lengths: list[int] = []
        self._digests = bytearray()

    def add(self, key: str, line: bytes) -> None:
        self.keys.append(key)
        self._lengths.append(len(line))
        self._digests += _digest(line)

    def as_json(self) -> dict[str, object]:
        return {"keys": self.keys, "lengths": self._lengths, "digests": self._digests.hex()}


class StoredRecords(MutableMapping):
    """A mapping of record id to record, backed by rows in one file.

    A record, once read or assigned, stays the same object, as in a dictionary.
    Copies are independent: neither sees what is later changed in the other.
    Reads share one descriptor and no file position, so threads and forked
    processes may use it, and pruning the file does not disturb an open reader.
    """

    def __init__(self, path: Path, stored: Descriptor, index: dict, start: int, end: int):
        keys = index["keys"]
        self._path = path
        self._stored = stored
        self._positions = {key: at for at, key in enumerate(keys)}
        self._offsets = array("Q", accumulate(index["lengths"], initial=start))
        self._digests = bytes.fromhex(index["digests"])
        self._held: dict[str, object] = {}
        if (not len(self._positions) == len(keys) == len(self._offsets) - 1
                or len(self._digests) != len(keys) * _DIGEST_SIZE or self._offsets[-1] != end):
            raise ValueError("inconsistent source record index")

    def decode(self, line: bytes) -> tuple[str, object]:
        raise NotImplementedError

    def read(self, key: str) -> object:
        """Decode one stored record without keeping it."""
        position = self._positions[key]
        start, end = self._offsets[position], self._offsets[position + 1]
        line = self._stored.read(end - start, start)
        at = position * _DIGEST_SIZE
        if _digest(line) != self._digests[at:at + _DIGEST_SIZE]:
            self._path.unlink(missing_ok=True)
            raise ValueError(f"stored source record {key} was damaged; its cache {self._path} "
                             "has been removed, so run this again")
        named, record = self.decode(line)
        if named != key:
            raise ValueError(f"stored source record {key} is indexed under another id")
        return record

    def __getitem__(self, key: str) -> object:
        try:
            return self._held[key]
        except KeyError:
            return self._held.setdefault(key, self.read(key))

    def __setitem__(self, key: str, record: object) -> None:
        self._held[key] = record

    def __delitem__(self, key: str) -> None:
        if key not in self:
            raise KeyError(key)
        self._held.pop(key, None)
        if key in self._positions:
            self._positions = {one: at for one, at in self._positions.items() if one != key}

    def __contains__(self, key: object) -> bool:
        return key in self._held or key in self._positions

    def __iter__(self) -> Iterator[str]:
        yield from self._positions
        yield from [key for key in self._held if key not in self._positions]

    def __len__(self) -> int:
        return len(self._positions) + sum(key not in self._positions for key in self._held)

    def viewed(self, kind: type[StoredRecords]) -> StoredRecords:
        """The same stored rows, decoded another way."""
        other = object.__new__(kind)
        other.__dict__.update(self.__dict__, _held={})
        return other

    def copy(self) -> StoredRecords:
        return copy.deepcopy(self)

    __copy__ = copy

    def __deepcopy__(self, memo: dict) -> StoredRecords:
        other = self.viewed(type(self))
        other._held = copy.deepcopy(self._held, memo)
        return other


class RecordData(Mapping):
    """The plain data of parsed or already plain records, looked up when asked for."""

    def __init__(self, records: Mapping):
        self._records = records

    def __getitem__(self, key: str) -> object:
        record = self._records[key]
        return getattr(record, "data", record)

    def __contains__(self, key: object) -> bool:
        return key in self._records

    def __iter__(self) -> Iterator[str]:
        return iter(self._records)

    def __len__(self) -> int:
        return len(self._records)
