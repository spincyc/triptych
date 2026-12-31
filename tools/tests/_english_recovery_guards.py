"""The 1962 English recovery audited on 2026-10-23, and what became of it.

The audit is history: its counts and hashes are read from the commit whose tree
holds exactly the files it names. The live library has grown since, and what is
asked of it is that every recovered text is still held as recorded, unless a
later commit corrected it on purpose. `_source_batch_guards.later()` names those
corrections; REPLACED_BEFORE_THE_NEXT_BATCH names the one that is older than the
batch that file describes.
"""
from functools import lru_cache
import json
import subprocess
import tomllib
import unittest

import yaml

import _source_batch_guards as batch

ROOT = batch.ROOT
AUDIT_PATH = "src/sources/inventories/roman-1962-english-recovery-2026-10-23.toml"
# "Complete sourced prayers and reader contexts", 2026-10-26: the last commit
# that wrote the audit, and the one whose files have the hashes it records.
RECORDED_REVISION = "da270a0394ba7689e7a66bdfe4fa99bec0418674"
REPLACED_BEFORE_THE_NEXT_BATCH = {
    ("palm-sunday", "main", "First Antiphon at the Distribution of Palms", "all", 1): {
        "sha256": "056c57b08c0271cfaf6f8db075f698c8d39c08841ce63989441cac71466968a4",
        # The printed page has "olive branches", without the hyphen.
        "commit": "0b7da814a9 2026-10-30 Expand missal English sources and reconcile reader verification"},
}


@lru_cache(maxsize=None)
def recorded_bytes(relative):
    """One file as the audit recorded it."""
    shown = subprocess.run(["git", "-C", str(ROOT), "show", f"{RECORDED_REVISION}:{relative}"], capture_output=True)
    if shown.returncode == 0:
        return shown.stdout
    known = subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", RECORDED_REVISION + "^{commit}"],
                           capture_output=True)
    if known.returncode:
        raise unittest.SkipTest(f"this clone does not hold the recorded recovery ({RECORDED_REVISION[:10]})")
    raise FileNotFoundError(relative)


def recorded_hashes(paths):
    """The SHA-256 of many recorded files, read through one Git process."""
    recorded_bytes(AUDIT_PATH)  # skips where the commit is not held
    hashes = {}
    with subprocess.Popen(["git", "-C", str(ROOT), "cat-file", "--batch"],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as git:
        for path in paths:
            git.stdin.write(f"{RECORDED_REVISION}:{path}\n".encode())
            git.stdin.flush()
            header = git.stdout.readline().split()
            batch.require(header[-1] != b"missing", "a recorded file is not in its commit " + path)
            hashes[path] = batch.digest(git.stdout.read(int(header[2])))
            git.stdout.read(1)
        git.stdin.close()
    return hashes


@lru_cache(maxsize=1)
def audit():
    """The audit, which nobody may rewrite."""
    raw = (ROOT / AUDIT_PATH).read_bytes()
    batch.require(raw == recorded_bytes(AUDIT_PATH), "the audit of 2026-10-23 is history and was edited")
    return tomllib.loads(raw.decode())


@lru_cache(maxsize=1)
def recorded_ledger():
    return tomllib.loads(recorded_bytes(batch.ENGLISH_PATH).decode())


def recorded_calendar():
    return yaml.load(recorded_bytes(batch.YAML_PATH), Loader=yaml.CSafeLoader)


def identity(row):
    return (row["mass"], row.get("form_id", "main"), row["proper"], row.get("cycle", "all"), row.get("occurrence", 1))


@lru_cache(maxsize=1)
def recorded_english():
    rows = {identity(row): row for row in recorded_ledger()["entries"]}
    batch.require(len(rows) == len(recorded_ledger()["entries"]), "one recorded English record for one place")
    return rows


def correction(key):
    """The later commit that corrected a recorded English record, with its present hash, or None."""
    return REPLACED_BEFORE_THE_NEXT_BATCH.get(key) or batch.later()["english"].get(batch.canonical(key))


def assert_recorded_english_is_held(overlay):
    """No English record of the recovery is lost, or changed without a named correction."""
    for key, row in recorded_english().items():
        batch.require(key in overlay, f"a recovered English record is lost {key}")
        change = correction(key)
        batch.require(batch.digest(batch.canonical(batch.english_part(overlay[key])))
                      == (change["sha256"] if change else batch.digest(batch.canonical(row))),
                      f"changed without a recorded correction: english {key}")


def recovered_entries(overlay, artifact_id):
    """The English records of one recovery batch.

    Each is the live one, without the Spanish that the loader has joined to it
    since 2026-12-16. Where a later commit put another text in its place, it is
    the recorded one: its source passages are still held and still checked.
    """
    assert_recorded_english_is_held(overlay)
    entries = {key: batch.english_part(row) for key, row in overlay.items()
               if row.get("publication_artifact_id") == artifact_id}
    for key, row in recorded_english().items():
        if row.get("publication_artifact_id") == artifact_id and correction(key):
            entries.setdefault(key, row)
    return entries


def assert_recorded_latin_is_held(slots):
    """Every Latin text the audit names reads as it did, unless a commit corrected it."""
    corrected = {}
    for key, change in batch.later()["latin"].items():
        owner = json.loads(key)
        corrected.setdefault((owner["mass"], owner["proper"], owner["occurrence"]), set()).add(change["sha256"])
    rows = [(tuple(row["target"]), row["target_latin_sha256"]) for row in audit()["accepted"]]
    rows += [(tuple(target), group["target_latin_sha256"])
             for group in audit()["remaining_groups"] for target in group["targets"]]
    for key, recorded in rows:
        text = slots[key].get("text")
        if recorded == "not-held":
            continue  # 40 prayers had no Latin then; a later text for them is a gain.
        batch.require(bool(text), f"a recorded Latin text is lost {key}")
        batch.require(batch.digest(text) in {recorded, *corrected.get((key[0], key[2], key[4]), ())},
                      f"changed without a recorded correction: latin {key}")
