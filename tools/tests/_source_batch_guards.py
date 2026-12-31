"""The missal source batch accepted on 2026-11-12, and what became of it.

The batch is history. Its replay reads the accepted files from the commit that
holds them, never from the working tree. The library has grown since, so the
live checks ask what a later change could break: every text the batch accepted
is still here and still reads as accepted, unless `later()` names the commit
that corrected it. This is accounting over a reviewable fixture, never a
publication permission or source-reading oracle. Live body, provenance and
rights tests keep using live inputs.
"""
from __future__ import annotations
import copy,hashlib,io,json,subprocess,tarfile,tempfile,tomllib,unittest
from functools import lru_cache
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[2]
YAML_PATH='src/sources/calendars/roman-1962/propers.yaml'
LATIN_PATH='src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml'
ENGLISH_PATH='src/sources/inventories/roman-1962-proper-translations-v1.toml'
FIXTURE_PATH='tools/tests/fixtures/missal-source-batch-20261023.json'
LATER_PATH='tools/tests/fixtures/missal-source-batch-20261023-later.json'
BOOKS=('missal','postconciliar','roman-1962','roman-pre-1955')
PROJECTION='src/sources/works/triptych/roman-1962-latin-proper-editorial-projection/'
ENGLISH_WORKS=tuple('src/sources/works/'+n+'/'for n in ('francis-xavier-lasance','eugene-cummiskey','edward-caswall'))
# The commit whose tree holds the accepted files. The synthetic controls of
# test_source_batch_guards.py set None and keep their small batch in ROOT.
ACCEPTED_REVISION='c91bab7b70ced4102adc36c272b519962588434e'
def canonical(value):return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def digest(value):return hashlib.sha256(value.encode()if isinstance(value,str)else value).hexdigest()
def require(condition,label):
 if not condition:raise AssertionError('frozen source batch: '+label)


@lru_cache(maxsize=32)
def _accepted_blob(root, revision, relative):
    done = subprocess.run(['git', '-C', str(root), 'show', f'{revision}:{relative}'], capture_output=True)
    if done.returncode == 0:
        return done.stdout
    known = subprocess.run(['git', '-C', str(root), 'cat-file', '-e', revision + '^{commit}'], capture_output=True)
    if known.returncode:
        raise unittest.SkipTest(f'this clone does not hold the accepted source batch ({revision[:10]})')
    raise FileNotFoundError(relative)


def accepted_bytes(relative):
    """One file as the batch accepted it."""
    if ACCEPTED_REVISION is None:
        return (ROOT / relative).read_bytes()
    return _accepted_blob(ROOT, ACCEPTED_REVISION, relative)


@lru_cache(maxsize=1)
def _accepted_folder():
    folder = tempfile.TemporaryDirectory(prefix='accepted-source-batch-')
    done = subprocess.run(['git', '-C', str(ROOT), 'archive', ACCEPTED_REVISION, 'src/sources/calendars',
                           *(f'src/sources/inventories/{book}-*' for book in BOOKS)], capture_output=True)
    if done.returncode:
        raise unittest.SkipTest(f'this clone does not hold the accepted source batch ({ACCEPTED_REVISION[:10]})')
    root = Path(folder.name)
    with tarfile.open(fileobj=io.BytesIO(done.stdout)) as archive:
        archive.extractall(root, filter='data')
    # The calendars and the Missals' ledgers are the accepted ones, the rest the library's own.
    for here in (ROOT, ROOT / 'src', ROOT / 'src/sources', ROOT / 'src/sources/inventories'):
        for path in here.iterdir():
            view = root / path.relative_to(ROOT)
            if not view.exists() and not path.name.startswith(tuple(book + '-' for book in BOOKS)):
                view.symlink_to(path)
    return folder


def accepted_sources():
    """`src/sources` with the calendars and ledgers as the batch accepted them.

    For the checks that count or partition the batch itself. A check of rights,
    or of what a reader is given today, reads the live library.
    """
    return Path(_accepted_folder().name) / 'src/sources'


@lru_cache(maxsize=1)
def later():
    """Every later change of an accepted text or file: its present hash and its commit."""
    path = ROOT / LATER_PATH
    data = json.loads(path.read_text()) if path.is_file() else {'latin': {}, 'english': {}, 'source_files': {}, 'retired': {}}
    for kind in ('latin', 'english', 'source_files'):
        for key, row in data[kind].items():
            require(row.get('sha256') and row.get('commit'), 'a later change states its hash and its commit ' + key)
    return data


def _require_as_accepted(kind, key, actual, accepted):
    change = later()[kind].get(key)
    require(actual == (change['sha256'] if change else accepted),
            f'changed without a recorded correction: {kind} {key}')


def held_file(relative):
    """The hash and size of a source file, or of its delivery entry where only that is here.

    Some page images are delivered from an archive that a checkout need not hold;
    `tools/artifact-store` checks the archive against the same entry.
    """
    from _artifact_store import known_external, resolve
    try:
        payload = resolve(ROOT, relative, fetch=False).read_bytes()
        return digest(payload), len(payload)
    except FileNotFoundError:
        entry = known_external(ROOT, relative)
        require(entry is not None, 'neither the file nor its delivery entry is here ' + str(relative))
        return entry['sha256'], entry['bytes']


def held_sha256(relative):
    return held_file(relative)[0]


def _delivery_entries(source_pins):
    """Delivery may relocate bytes; its complete reviewed declaration stays pinned."""
    from _artifact_store import INDEX_PATH, delivery_entries
    require(INDEX_PATH in source_pins,
            'external delivery index must belong to accepted input manifest')
    require(digest((ROOT / INDEX_PATH).read_bytes()) == source_pins[INDEX_PATH],
            'exact accepted external delivery index bytes')
    return delivery_entries(ROOT)


def _current_input_bytes(relative, source_pins):
    """Read actual local evidence; never substitute a declaration for its bytes."""
    path = ROOT / relative
    if path.is_file():
        return path.read_bytes()
    if 'src/sources/artifact-delivery.json' not in source_pins:
        raise FileNotFoundError(relative)
    require(relative in source_pins,
            'external source input must belong to accepted input manifest ' + relative)
    entries = {entry['path']: entry for entry in _delivery_entries(source_pins)}
    entry = entries.get(relative)
    require(entry is not None and entry['kind'] == 'source-evidence',
            'missing input is not declared source evidence ' + relative)
    require(entry['sha256'] == source_pins[relative],
            'external declaration must retain exact accepted source hash ' + relative)
    from _source_delivery_policy import external_source_identity
    from _artifact_store import resolve
    identity = external_source_identity(ROOT, relative)
    require(identity is not None and identity['sha256'] == source_pins[relative],
            'exact external source artifact owner ' + relative)
    return resolve(ROOT, relative, fetch=False).read_bytes()


def _current_namespace_files(prefixes, data):
    """Enumerate physical text and declared binaries, then hash the actual bytes."""
    pins = {row['path']: row['post_sha256'] for row in _bound_manifest_rows(data)}
    paths = {str(path.relative_to(ROOT)) for prefix in prefixes
             for path in (ROOT / prefix).rglob('*') if path.is_file()}
    if 'src/sources/artifact-delivery.json' in pins:
        paths.update(entry['path'] for entry in _delivery_entries(pins)
                     if entry['path'].startswith(prefixes))
    return {path: digest(_current_input_bytes(path, pins)) for path in paths}


def _assert_accepted_files(prefixes, expected, data, label):
    """Every accepted file under these works is still here with its bytes."""
    for row in _bound_manifest_rows(data):
        if row['path'].startswith(prefixes):
            expected[row['path']] = row['post_sha256']
    if ACCEPTED_REVISION is None:
        actual = _current_namespace_files(prefixes, data)
        require(set(actual) == set(expected), f'exact entire current {label} source-file identities')
    else:
        actual = {path: held_sha256(path) for path in expected}
    for path, want in expected.items():
        _require_as_accepted('source_files', path, actual[path], want)
    return actual


def _bound_manifest_rows(data):
 """Verify the exact bound bytes on every consumption, including warm calls."""
 manifest_path=Path(data['source_input_manifest_path'])
 require(not manifest_path.is_absolute()and '..'not in manifest_path.parts,'manifest must be repository relative')
 try: manifest_raw=(ROOT/manifest_path).read_bytes()
 except OSError as error: raise AssertionError('frozen source batch: source input manifest missing')from error
 require(digest(manifest_raw)==data['source_input_manifest_sha256'],'exact source input manifest bytes')
 manifest=json.loads(manifest_raw)
 return manifest if isinstance(manifest,list)else manifest['files']
@lru_cache(maxsize=1)
def fixture():
 data=json.loads((ROOT/FIXTURE_PATH).read_text())
 require(data['schema']=='triptych-test-source-batch/v1','fixture schema')
 acceptance=data['acceptance']
 require(acceptance['status']=='accepted','source input acceptance is pending')
 relative=Path(acceptance['receipt_path'])
 require(not relative.is_absolute()and '..'not in relative.parts,'receipt must be repository relative')
 try: raw=(ROOT/relative).read_bytes()
 except OSError as error: raise AssertionError('frozen source batch: acceptance receipt missing')from error
 require(digest(raw)==acceptance['receipt_sha256'],'exact acceptance receipt bytes')
 receipt=json.loads(raw)
 require(receipt['status']=='accepted'and receipt['scope']=='missal-source-batch','accepted receipt scope')
 require(receipt['source_input_manifest_sha256']==data['source_input_manifest_sha256'],'acceptance bound to exact source input manifest')
 rows=_bound_manifest_rows(data)
 source_pins={r['path']:r['post_sha256']for r in rows}
 require(len(source_pins)==len(rows),'duplicate source manifest path')
 for relative,want in source_pins.items():
  path=Path(relative)
  require(not path.is_absolute()and '..'not in path.parts,'source manifest path must be repository relative')
  # Of the accepted commit, only the files that are replayed are read again.
  if ACCEPTED_REVISION is not None and relative not in data['files']:continue
  try: current=_current_input_bytes(relative,source_pins)if ACCEPTED_REVISION is None else accepted_bytes(relative)
  except (OSError,ValueError) as error: raise AssertionError('frozen source batch: accepted source input missing or invalid '+relative)from error
  require(digest(current)==want,'entire accepted source input '+relative)
 for relative,spec in data['files'].items():
  require(source_pins.get(relative)==spec['after_sha256'],'every replay input belongs to accepted input manifest '+relative)
 return data
def key_string(key):return canonical(key.as_dict())
def historical_bytes(relative,current=None):
 """The file before the batch: check the entire accepted one, then reverse its slices."""
 raw=accepted_bytes(relative)if current is None else current.encode()if isinstance(current,str)else current
 spec=fixture()['files'].get(relative)
 if spec is None:return raw
 require(digest(raw)==spec['after_sha256'],relative+' entire accepted bytes')
 lines=raw.splitlines(keepends=True);end=0
 for h in spec['hunks']:
  start,stop=h['after_lines'];require(0<=start<=stop<=len(lines)and start>=end,relative+' replacement bounds');end=stop
  require(digest(b''.join(lines[start:stop]))==h['after_slice_sha256'],relative+' exact accepted slice')
 result=list(lines)
 for h in reversed(spec['hunks']):
  start,stop=h['after_lines'];result[start:stop]=[h['before_utf8'].encode()]
 result=b''.join(result)
 require(digest(result)==spec['before_sha256'],relative+' entire historical bytes')
 return result
def historical_text(relative,current=None):return historical_bytes(relative,current).decode()
@lru_cache(maxsize=1)
def _parsed(raw):return yaml.load(raw,Loader=yaml.CSafeLoader)
def accepted_document():
 """The 1962 calendar as the batch accepted it. Copy it before changing it."""
 return _parsed(accepted_bytes(YAML_PATH))
def historical_document(document=None):
 """The 1962 calendar before the batch."""
 document=accepted_document()if document is None else document
 require(digest(canonical(document))==fixture()['current_roman_document_sha256'],'entire accepted parsed document before historical replay')
 return yaml.load(historical_bytes(YAML_PATH),Loader=yaml.CSafeLoader)
def expected_latin_body(identity):
 """The state and hash an accepted Latin body has today; None if the batch held no such body."""
 accepted=fixture()['latin_current_bodies'].get(identity);change=later()['latin'].get(identity)
 return {'state':'present','body_sha256':change['sha256']}if accepted and change else accepted
def assert_current_latin(records,calendar='roman-1962'):
 """No accepted Latin record is lost, and each 1962 one still covers its accepted words."""
 actual={key_string(k):v for k,v in records.items()}
 for key in fixture()['latin_current_rows'][calendar]:
  if key not in actual and later()['retired'].get(calendar,{}).get(key):continue
  require(key in actual,'an accepted Latin record is lost '+calendar+' '+key)
  body=expected_latin_body(key)
  # The older book may hold words of its own in the same place.
  if calendar=='roman-1962'and body and body['body_sha256']:
   require(actual[key]['text_sha256']==body['body_sha256'],'changed without a recorded correction: latin '+key)
def historical_latin_records(records,calendar='roman-1962'):
 assert_current_latin(records,calendar)
 base=fixture()['latin_baseline_rows']['roman-1962'if calendar=='roman-pre-1955'else calendar]
 return {k:r for k,r in records.items()if key_string(k)in base}
def accepted_latin_records():
 """The 1962 Latin records as the batch accepted them, defaults applied."""
 from _proper_latin import read_sidecar
 records,problems=read_sidecar(accepted_sources()/'inventories/roman-1962-proper-latin-provenance-v1.toml')
 require(not problems,'accepted Latin records')
 return records
def accepted_prior_records():
 """Of those, the ones that were already there before the batch."""
 return {k:r for k,r in accepted_latin_records().items()if key_string(k)in fixture()['latin_baseline_rows']['roman-1962']}
def assert_permitted_owners(permitted):
 actual={(calendar,key_string(k))for calendar,k,row in permitted}
 expected={('roman-1962',key)for key in fixture()['latin_permitted_keys']}
 require(expected<=actual,'an accepted permission is lost')
def projection_specs():
 specs=copy.deepcopy(fixture()['new_projection_specs'])
 for row in specs.values():
  for field in ('publication_source_ids','projected_from'):row[field]=set(row[field])
 return specs
def add_projection_specs(specs):
 additions=projection_specs()
 require(set(specs).isdisjoint(additions),'new projection editions cannot override historical literal edition oracles')
 specs.update(additions)
def accepted_projection_files():
 """The editorial-projection files of the batch: those from before it and its own."""
 data=fixture()
 return set(data['projection_baseline_source_files'])|{row['path']for row in _bound_manifest_rows(data)if row['path'].startswith(PROJECTION)}
def assert_current_projection_source_files():
 """Preserve every historical projection file plus explicit accepted deltas."""
 data=fixture()
 _assert_accepted_files((PROJECTION,),dict(data['projection_baseline_source_files']),data,'project-projection')
def projection_artifact_specs():
 specs=copy.deepcopy(fixture()['new_projection_artifact_specs'])
 for row in specs.values():
  for field in ('publication_source_ids','projected_from'):row[field]=set(row[field])
 return specs
def assert_supplemented_owners(rows):
 actual={key_string(k):ids for k,ids in rows};expected=fixture()['latin_current_supplements']
 require(len(actual)==len(rows),'one supplemented row for one owner')
 require({k:actual.get(k)for k in expected}==expected,'exact supplemented owner/witness pairs')
def assert_live_baseline_bodies(document):
 """Every Latin body the batch accepted is still in the live calendar, in the same words."""
 from _proper_latin import body_owners
 actual={key_string(k):{'state':s,'body_sha256':digest(b)if b is not None else None}for k,b,s in body_owners(document)}
 for key in fixture()['latin_current_bodies']:
  require(actual.get(key)==expected_latin_body(key),'changed without a recorded correction: latin '+key)
def expected_english_sha256(identity):
 """The hash an accepted English record has today; None if the batch held no such record."""
 change=later()['english'].get(identity)
 return change['sha256']if change else fixture()['roman_current_english_positive'].get(identity)
def english_part(row):
 """The record without the other languages that the loader now joins to it."""
 return {**row,'translations':[t for t in row['translations']if t.get('lang')=='en']}if row.get('translations')else row
@lru_cache(maxsize=1)
def accepted_english():
 """Every English record as the batch accepted it, by its place."""
 rows={(r['mass'],r.get('form_id','main'),r['proper'],r.get('cycle','all'),r.get('occurrence',1)):r
       for r in tomllib.loads(accepted_bytes(ENGLISH_PATH).decode())['entries']}
 require({canonical(k):digest(canonical(r))for k,r in rows.items()}==fixture()['roman_current_english_positive'],'accepted English records')
 return rows
def assert_current_english_entries(entries):
 """Every accepted English record is still held, and unchanged unless a commit is named."""
 actual={canonical(k):v for k,v in entries.items()}
 for key in fixture()['roman_current_english_positive']:
  require(key in actual,'an accepted English record is lost '+key)
  require(digest(canonical(english_part(actual[key])))==expected_english_sha256(key),'changed without a recorded correction: english '+key)
def historical_english_entries(entries):
 """The 219 English records of the first cohort, each as it was accepted."""
 assert_current_english_entries(entries)
 keys=fixture()['english_219_keys'];changed=later()['english']
 selected={k:accepted_english()[k]if canonical(k)in changed else english_part(v)for k,v in entries.items()if canonical(k)in keys}
 require({canonical(k):digest(canonical(v))for k,v in selected.items()}==keys,'historical219 English dictionaries')
 return selected

def assert_current_english_coverage(row,calendar):
 """No calendar has fewer English texts, or fewer places for them, than the batch left it."""
 expected=fixture()['english_coverage'][calendar]
 for field in ('slots','with_english'):require(row[field]>=expected[field],f'English coverage fell: {calendar} {field}')

def historical_english_coverage(calendar):
 """Check an old coverage claim against its exact source/positive cohort."""
 import runpy
 propers=runpy.run_path(str(ROOT/'tools/mass-propers'))
 document=yaml.load(historical_bytes(YAML_PATH),Loader=yaml.CSafeLoader)
 ledger=tomllib.loads(historical_text(ENGLISH_PATH))
 all_targets={canonical(propers['translation_record_identity'](r,document))for table in ('entries','untranslated')for r in ledger.get(table, [])}
 require(len(all_targets)==len(ledger['entries'])+len(ledger.get('untranslated', [])),'historical English owner categories disjoint')
 positives=set(fixture()['english_219_keys']);require(positives<=all_targets,'historical positive cohort belongs to original target universe')
 excluded=set()
 if calendar=='roman-pre-1955':
  child=tomllib.loads(historical_text('src/sources/inventories/roman-pre-1955-proper-translations-v1.toml'))
  excluded={canonical(propers['translation_record_identity'](r))for r in child['inherited_inapplicable']}
  require(len(excluded)==len(child['inherited_inapplicable']),'historical child suppressions distinct')
  require(excluded<=all_targets,'historical child suppressions belong to parent universe')
 else:require(calendar=='roman-1962','historical English calendar scope')
 targets=all_targets-excluded;available=positives-excluded
 return {'slots':len(targets),'with_english':len(available),'ledgered_untranslated':len(targets-available),'inherited_inapplicable_records':len(excluded)}
def historical_english_source_files():
 """Validate the accepted files of the English works, return old audit hashes.

 The returned historical hashes are never installed as source bytes. In
 particular, an accepted later source-identity qualification stays current.
 """
 data=fixture()
 actual=_assert_accepted_files(ENGLISH_WORKS,dict(data['english_baseline_source_files']),data,'English')
 historical=data['english_historical_source_files']
 require(set(historical)<=set(actual),'missing original historical English source file')
 return dict(historical)

def historical_english_absence(key):
 rows=fixture()['english_historical_absence_scope']['rows']
 identity=canonical(key)
 require(identity in rows,'unfrozen historical English absence '+identity)
 return copy.deepcopy(rows[identity])

def explicit_cross_supplement(key,extra):
 return canonical([key_string(key),extra])in fixture()['cross_supplement_specs']
def assert_explicit_cross_supplement(key,ids,extra,primary,supplement):
 spec=fixture()['cross_supplement_specs'][canonical([key_string(key),extra])]
 require(ids==spec['publication_source_ids'],'exact cross-printing source array')
 require((primary['id'],primary['edition_id'],supplement['id'],supplement['edition_id'])==(spec['primary_artifact_id'],spec['primary_edition_id'],spec['supplement_artifact_id'],spec['supplement_edition_id']),'exact cross-printing owner/artifact/edition pair')
