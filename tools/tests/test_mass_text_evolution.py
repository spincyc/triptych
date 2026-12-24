"""The `mass/*` refs: a diff there is a change in the Mass, and nothing else."""
from __future__ import annotations

import json
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import tomllib
from types import SimpleNamespace
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import _act_history_mass as mass
import _parallel_mass_repo as emitter
import _qualified_public_domain as qualified

INVENTORY = mass.load_inventory(ROOT / mass.INVENTORY)
FORM = mass.Form.from_record(INVENTORY["comparison_form"])

# Two readings of the Roman Canon as the books print them (Rome 1570, Rome 1604).
HANC_1570 = ("Tenens manus extensas super oblata, dicit. Hanc igitur oblationem servitutis nostrae, sed et cunctae "
             "familiae tuae, quaesumus Domine, ut placatus accipias: Iungit manus. Per Christum Dominum nostrum.")
HANC_1604 = ("Tenens manus expansas super oblata dicit.\nHAnc igitur oblationem seruitutis nostræ, sed & cunctæ "
             "familiæ tuæ,\nquæsumus, Domine, vt placatus accipias. Iungit manus. Per Christum Dominum nostrum. Amen.")
TEXTS = {
    "book-1570": {"hanc-igitur": HANC_1570, "supplices": "Supplices te rogamus, omnipotens Deus: iube haec perferri."},
    "book-1604": {"hanc-igitur": HANC_1604, "supplices": "SVpplices te rogamus omnipotens Deus, iube hæc perferri."},
    "book-1635": {"hanc-igitur": HANC_1604.upper(), "supplices": "Supplices te rogamus omnipotens Deus; iube haec perferri"},
}
ACTS = mass.Acts({"latin-missal": {"acts": [
    {"id": "pius", "date": "1570-07-14", "title": "Pius"},
    {"id": "clement", "date": "1604-07-07", "title": "Clement", "parents": ["pius"]},
    {"id": "john", "date": "1962-11-13", "title": "John", "parents": ["clement"]},
    {"id": "elsewhere", "date": "1962-11-13", "title": "Elsewhere"},
]}})
WITHHELD = {"unit": "canon/hanc-igitur", "after": "ut placatus accipias", "status": "withheld",
            "citation": "A decree, 1962", "reason": "no rights basis is recorded"}


def payload(texts: dict[str, str]) -> dict:
    return {"title": "A book", "sources": [], "units": [
        {"unit_id": slug, "native_path": ["canon", f"{number:02d}-{slug}"], "kind": "prayer", "text": text}
        for number, (slug, text) in enumerate(texts.items(), 1)]}


def state(name: str, date: str, texts=(), **more) -> dict:
    return {"id": name, "date": date, "change": f"The state of {name}", "texts": list(texts), **more}


def use(*states: dict, **more) -> dict:
    return {"id": "roman", "title": "The Roman Mass", "about": "A fixture.", "section": "canon", "states": list(states), **more}


CHAIN = (
    state("1570", "1570-07-14", ["book-1570"], act="latin-missal/pius"),
    state("1604", "1604-07-07", ["book-1604"], act="latin-missal/clement", parent="1570", shows=["-extensas", "+expansas", "+Amen"]),
    state("1635", "1635", ["book-1635"], parent="1604"),
)
RECEIPTS = {("book-1604", "book-1570"): "one-parentage.json", ("book-1635", "book-1604"): "two-parentage.json"}


class Fixture(unittest.TestCase):
    acts = ACTS

    def setUp(self):
        held = tempfile.TemporaryDirectory()
        self.addCleanup(held.cleanup)
        self.root = Path(held.name)
        books = self.root / mass.BOOKS
        books.mkdir(parents=True)
        for name in TEXTS:
            (books / f"{name}.json").write_text(json.dumps({
                "title": name, "witnesses": [{"edition_id": f"edition.{name}"}], "date": {"label": name[-4:]},
                "collation_path": f"{mass.BOOKS}/review.json"}))
        (books / "review.json").write_text(json.dumps({"checked_on": "2026-01-02"}))

    def resolve(self, *uses: dict, receipts=RECEIPTS, **more):
        data = {"comparison_form": INVENTORY["comparison_form"], "default_use": "roman", "uses": list(uses)}
        payloads = {name: payload(texts) for name, texts in TEXTS.items()}
        found, awaited = mass.resolve(data, self.root, payloads, receipts, self.acts, **more)
        return data, found, awaited

    def plan(self, *uses: dict, **more) -> mass.Plan:
        data, found, awaited = self.resolve(*uses, **more)
        return mass.plan(data, found, awaited, self.acts, license_bytes=b"licence\n", third_party=b"notices\n",
                         shift=emitter.YEAR_SHIFT, policy=emitter.TIMESTAMP_POLICY)

    def publish(self, made: mass.Plan, name: str = "out.git") -> tuple[Path, dict]:
        out = self.root / name
        return out, mass.publish(self.root, out, made=made)

    def git(self, repo: Path, *args: str) -> str:
        return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True).stdout.decode()


class ComparisonFormTests(unittest.TestCase):
    def test_a_printer_s_choices_are_folded(self):
        for one, other in (
            ("domine", "Domine"), ("secula seculorum", "sæcula sæculórum"), ("cælum", "coelum"), ("vt viuo", "ut vivo"),
            ("quęsumus & cęlum", "quaesumus et caelum"), ("Iuuenis eius", "Juvenis ejus"), ("nec non", "necnon"),
            ("bene✠dixit", "bene ✠ dixit"), ("San✠ctificas", "sancti✠ficas"), ("Amen.", "Amen"), ("R. Amen", "℟. Amen"),
            ("Melchisedec", "Melchisedech"), ("memento, Domine:\nfamulorum", "memento Domine famulorum"),
            ("τὸν Κύριον", "ΤΌΝ κύριον"), ("և", "եւ"), ("աւրհնեալ", "օրհնեալ"), ("ǽterne", "aeterne"),
        ):
            with self.subTest(one=one, other=other):
                self.assertEqual(FORM.words(one), FORM.words(other))

    def test_a_different_word_is_never_folded(self):
        for one, other in (
            ("manus extensas", "manus expansas"), ("et extensis manibus", "deinde extensis manibus"),
            ("Dominum nostrum", "Dominum nostrum. Amen"), ("deinde manibus extensis", "deinde extensis manibus"),
            ("tibi reddunt", "tibique reddunt"), ("his defunctis", "iis defunctis"), ("dextra", "dextera"),
            ("aeterne Deus", "aeternae Deus"), ("N.", "N. et N."), ("postquam", "posteaquam"), ("ἡ", "ἧ"), ("ὁ", "ὃ"),
            ("benedixit ✠", "benedixit"), ("filii tui", "filii"),
        ):
            with self.subTest(one=one, other=other):
                self.assertNotEqual(FORM.words(one), FORM.words(other))

    def test_folding_what_is_folded_changes_nothing(self):
        for text in (HANC_1570, HANC_1604, "Memento Domine N. et N. bene✠dixit", "Τὸν ἐπινίκιον ὕμνον ᾄδοντα"):
            words = FORM.words(text)
            self.assertEqual(words, FORM.words(" ".join("N." if word == "n" else word for word in words)))

    def test_u_and_v_take_their_modern_places(self):
        for printed, shown in (("vt", "ut"), ("viuorum", "vivorum"), ("seruitutis", "servitutis"), ("sanguis", "sanguis"),
                               ("incruenti", "incruenti"), ("aduentus", "adventus"), ("tuum", "tuum"), ("iuuenis", "iuvenis"),
                               ("apparuit", "apparuit"), ("suauitatis", "suavitatis"), ("nouum", "novum"), ("manuum", "manuum"),
                               ("alleluia", "alleluia"), ("IV.", "iv"), ("V", "v"), ("erue", "erue"), ("saluum", "salvum")):
            self.assertEqual([shown], FORM.words(printed))

    def test_a_lone_letter_is_read_out_only_where_the_phrase_settles_it(self):
        self.assertEqual(FORM.words("Evangelium sancti Ioannis"), FORM.words("Evangelium S. Ioannis"))
        self.assertEqual(FORM.words("festis beatae Mariae"), FORM.words("festis B. Mariae"))
        self.assertEqual(["s", "emitte", "lucem"], FORM.words("S. Emitte lucem"))  # the priest's mark

    def test_a_cross_inside_a_word_leaves_the_word_whole_and_is_still_counted(self):
        three, one = FORM.words("pa ✠ ter: et fi ✠ lius: et Spiritus ✠ sanctus"), FORM.words("Pater, et Filius, ✠ et Spiritus sanctus")
        self.assertEqual([word for word in three if word != "✠"], [word for word in one if word != "✠"])
        self.assertEqual((3, 1), (three.count("✠"), one.count("✠")))

    def test_e_is_read_as_ae_only_in_the_books_that_write_it(self):
        old = FORM.for_book("paris-1481-canon-missae")
        self.assertEqual(["quae", "aeternae", "praeclarae"], old.words("que eterne preclarae"))
        self.assertEqual(["que", "eterne"], FORM.words("que eterne"))

    def test_slavonic_letters_are_folded(self):
        for one, other in (
            ("Ѡт Отца", "ѿ ѡтца"), ("рꙋкъ", "роукъ"), ("рѫцѣ", "рꙋцѣ"), ("ѥси", "еси"), ("всꙗ", "всѧ"), ("ѕвѣздою", "звѣздою"),
            ("Твоа", "твоѧ"), ("чѧсти", "части"), ("пакы", "паки"), ("пріемъ", "приѥмъ"), ("во", "въ"), ("со", "съ"), ("ко", "къ"),
            ("въсѣхъ", "всѣхъ"), ("възглашаетъ", "возглашаетъ"), ("съвершити", "совершити"), ("свѧщеннаго", "свѧщенаго"),
        ):
            with self.subTest(one=one):
                self.assertEqual(FORM.words(one), FORM.words(other))
        self.assertEqual(1, len(FORM.words("ап\u2dedлъ")))  # a letter above the line does not end the word
        words = FORM.words("Въ мірѣ и съ миромъ, твоа въсѧ чѧсть")
        self.assertEqual(words, FORM.words(" ".join(words)))

    def test_the_old_slavonic_spellings_are_folded(self):
        for one, other in (("безкръвнꙋю", "безкровнꙋю"), ("исплъненіе", "исполненіе")):
            with self.subTest(one=one):
                self.assertEqual(FORM.words(one), FORM.words(other))
        old = FORM.for_book("byzantine-slavonic-1617-chrysostom")
        self.assertEqual(old.words("іерей"), old.words("іереи"))  # one priest, printed without the mark on й

    def test_slavonic_words_that_look_alike_stay_apart(self):
        for one, other in (
            ("міръ", "миръ"), ("міромъ", "миромъ"), ("тебе", "тебѣ"), ("себе", "себѣ"), ("свой", "свои"), ("іерей", "іереи"),
            ("преложи", "преложивъ"), ("приносѧще", "приносимъ"), ("се", "сіе"), ("сіе", "сіѧ"), ("ѧ", "ю"),
            ("единочадый", "единородный"), ("приношеніе", "возношеніе"), ("нашъ", "вашъ"), ("и\u0483", "і\u0483"),
            ("страны", "странны"),
        ):
            with self.subTest(one=one):
                self.assertNotEqual(FORM.words(one), FORM.words(other))

    def test_a_spelling_may_be_folded_in_one_book_only(self):
        form = mass.Form.from_record({"id": mass.FORM_ID, "spellings": [
            {"form": "іерей", "variants": ["іереи"], "books": ["old"], "why": "one priest, printed without the mark on й"}]})
        old = form.for_book("old")
        self.assertEqual(old.words("іерей"), old.words("іереи"))
        for other in (form, form.for_book("new")):
            self.assertNotEqual(other.words("іерей"), other.words("іереи"))
        self.assertIn("only in old", mass._form_document(form).decode())

    def test_an_armenian_word_may_begin_with_an_apostrophe(self):
        self.assertEqual(["ի", "քեզ"], FORM.words("՚ի քեզ"))
        self.assertNotEqual(FORM.words("՚ի քեզ"), FORM.words("քեզ"))

    def test_an_ambiguous_or_chained_declaration_is_refused(self):
        def record(**more):
            return {"id": mass.FORM_ID, **more}
        for declared in (
            record(spellings=[{"form": "caelum", "variants": ["celum"]}, {"form": "coelum", "variants": ["celum"]}]),
            record(spellings=[{"form": "b", "variants": ["a"]}, {"form": "c", "variants": ["b"]}]),
            record(spellings=[{"form": "ut", "variants": ["vt"]}]),  # the letter rule folds it already
            record(e_for_ae=[{"books": ["x"], "words": ["aeterne", "aeternae"]}]),
            {"id": "another-form"},
        ):
            with self.subTest(declared=declared), self.assertRaises(mass.MassHistoryError):
                mass.Form.from_record(declared)


class LayoutTests(unittest.TestCase):
    def test_words_survive_and_untouched_lines_stay_identical(self):
        source = random.Random(1604)
        words = "te igitur clementissime pater per iesum christum supplices rogamus ac petimus uti accepta".split()
        for _ in range(300):
            old = [mass.Token(source.choice(words), source.choice((0, 0, 0, 1, 2, 3))) for _ in range(source.randint(1, 60))]
            before = mass.own_layout(old)
            new = [mass.Token(t.word, source.choice((0, 0, 1, 2, 3))) for t in old]  # another printer's points
            self.assertEqual([mass._shown(line) for line in before], [mass._shown(line) for line in mass.carried_layout(before, new)])
            at = source.randrange(len(new) + 1)
            new[at:at + source.randint(0, 3)] = [mass.Token("novum")] * source.randint(0, 12)
            after = mass.carried_layout(before, new)
            self.assertEqual([t.word for t in new], [t.word for line in after for t in line])
            self.assertTrue(all(after))

    def test_a_short_insertion_touches_one_line(self):
        before = mass.own_layout(FORM.tokens("Iungit manus. Per eumdem Christum Dominum nostrum. Amen."))
        after = mass.carried_layout(before, FORM.tokens("Iungit manus et caput inclinat. Per eumdem Christum Dominum nostrum. Amen."))
        self.assertEqual(["iungit manus et caput inclinat", "per eumdem christum dominum nostrum", "amen"],
                         [mass._shown(line) for line in after])


class HistoryTests(Fixture):
    def test_only_the_change_is_in_the_diff(self):
        repo, _ = self.publish(self.plan(use(*CHAIN)))
        diff = self.git(repo, "diff", "-U0", "mass/roman/1570", "mass/roman/1604", "--", mass.ORDO)
        changed = [line for line in diff.splitlines() if line[:1] in "+-" and line[:3] not in ("+++", "---")]
        self.assertEqual(["-    tenens manus extensas super oblata dicit", "+    tenens manus expansas super oblata dicit", "+    amen"], changed)
        self.assertIn("@@ CANON: Hanc igitur", diff)

    def test_a_printing_without_a_change_is_no_commit(self):
        repo, result = self.publish(self.plan(use(*CHAIN)))
        self.assertEqual(2, result["commits"])
        self.assertEqual(self.git(repo, "rev-parse", "mass/roman/1604"), self.git(repo, "rev-parse", "mass/roman/1635"))
        self.assertIn("No change of word, rubric or order", self.git(repo, "show", "mass/roman:EVOLUTION.md"))

    def test_the_counts_are_what_git_prints(self):
        repo, result = self.publish(self.plan(use(*CHAIN)))
        step = result["steps"][0]
        command = step["command"].replace("--word-diff", "--word-diff=porcelain")
        printed = self.git(repo, *command.split()[1:]).splitlines()
        added = [w for line in printed if line[:1] == "+" and line[:3] != "+++" for w in line[1:].split()]
        removed = [w for line in printed if line[:1] == "-" and line[:3] != "---" for w in line[1:].split()]
        self.assertEqual((len(added), len(removed)), (step["words_added"], step["words_removed"]))
        self.assertEqual((["expansas", "amen"], ["extensas"]), (added, removed))

    def test_apparatus_never_enters_a_later_commit(self):
        repo, _ = self.publish(self.plan(use(*CHAIN)))
        self.assertEqual(["ORDO-MISSAE.txt", "canon/hanc-igitur.txt"],
                         self.git(repo, "diff", "--name-only", "mass/roman/1570", "mass/roman/1604").split())
        self.assertEqual("1604: The state of 1604", self.git(repo, "show", "-s", "--format=%s", "mass/roman").strip())
        self.assertEqual("11604-07-07", self.git(repo, "show", "-s", "--format=%ad", "--date=short", "mass/roman").strip())

    def test_two_builds_are_one_repository(self):
        first, second = (self.publish(self.plan(use(*CHAIN)), name)[1] for name in ("a.git", "b.git"))
        self.assertEqual(first["ref_map_sha256"], second["ref_map_sha256"])

    def test_a_parent_needs_a_receipt(self):
        with self.assertRaisesRegex(mass.MassHistoryError, "no parentage receipt"):
            self.plan(use(*CHAIN), receipts={})

    def test_states_without_a_receipt_stand_on_their_own_roots(self):
        loose = [{key: value for key, value in row.items() if key != "parent"} for row in CHAIN[:2]]
        repo, result = self.publish(self.plan(use(*loose), receipts={}))
        self.assertEqual({"mass/roman-1570", "mass/roman-1604"}, set(result["branches"]))
        self.assertEqual("comparison", result["steps"][0]["edge"])
        for name in result["branches"]:
            self.assertEqual("1", self.git(repo, "rev-list", "--count", name).strip())
        self.assertIn("each stands on its own root", self.git(repo, "show", "mass/roman-1604:README.md"))

    def test_a_subject_must_be_borne_out_by_the_diff(self):
        for claim in ("+Alleluia", "-expansas", "~canon/supplices"):
            row = {**CHAIN[1], "shows": [claim]}
            with self.subTest(claim=claim), self.assertRaisesRegex(mass.MassHistoryError, "computed diff"):
                self.plan(use(CHAIN[0], row))

    def test_an_act_state_keeps_the_act_s_date(self):
        with self.assertRaisesRegex(mass.MassHistoryError, "the act is dated"):
            self.plan(use({**CHAIN[0], "date": "1571"}))

    def test_a_part_nobody_read_later_is_not_a_removal(self):
        order = ["canon", "communion"]
        both = {"id": "book-1570", "slots": {"canon/hanc-igitur": ["hanc-igitur"], "communion/supplices": ["supplices"]}}
        later = {"id": "book-1604", "slots": {"hanc-igitur": ["hanc-igitur"]}}
        made = self.plan(use({**CHAIN[0], "texts": [both]}, {**CHAIN[1], "texts": [later]}, sections=order))
        self.assertEqual([], made.steps[0].removed)
        self.assertIn("1570, `communion`: supplices", made.commits[0]["files"]["README.md"].decode())

    def test_a_blob_from_nowhere_is_refused(self):
        made = self.plan(use(*CHAIN))
        made.commits[1]["files"]["canon/hanc-igitur.txt"] = b"words nobody read\n"
        with self.assertRaisesRegex(mass.MassHistoryError, "unverified Mass text"):
            self.publish(made)
        self.assertFalse((self.root / "out.git").exists())


    def test_a_book_of_the_whole_order_may_rest_on_the_act_graph(self):
        whole = lambda name: [{"id": name, "section_from": "native-path"}]
        rows = [{**CHAIN[0], "texts": whole("book-1570")}, {**CHAIN[1], "texts": whole("book-1604")}]
        made = self.plan(use(*rows, sections=["canon"]), receipts={})
        self.assertEqual(["act graph: latin-missal/clement descends from latin-missal/pius"], made.steps[0].right.parent_basis)
        rows[1] = {**rows[1], "act": "latin-missal/elsewhere", "date": "1962-11-13"}
        with self.assertRaisesRegex(mass.MassHistoryError, "no parentage receipt from 1570 for the act graph"):
            self.plan(use(*rows, sections=["canon"]), receipts={})


class SpanTests(Fixture):
    def amended(self, **span):
        return use(*CHAIN[:2], state("1962", "1962-11-13", act="latin-missal/john", parent="1604",
                                     spans=[{**WITHHELD, **span}]))

    def test_only_the_changed_span_is_withheld(self):
        repo, result = self.publish(self.plan(self.amended()))
        diff = self.git(repo, "diff", "-U0", "mass/roman/1604", "mass/roman/1962", "--", mass.ORDO)
        changed = [line for line in diff.splitlines() if line[:1] in "+-" and line[:3] not in ("+++", "---")]
        notice = "[withheld: A decree, 1962: no rights basis is recorded]".replace(" ", "\u00a0")  # one word to Git
        self.assertEqual(["+    " + notice], changed)
        step = result["steps"][1]
        self.assertEqual((0, 0, 1), (step["words_added"], step["words_removed"], step["withheld_spans"]))
        self.assertIn("Everything else is carried and was not read again.", self.git(repo, "show", "mass/roman:README.md"))

    def test_the_rights_gate_refuses_words_without_a_basis(self):
        published = {"status": "published", "text": "verba nova", "first_publication_year": 1962}
        for span, reason in (
            ({"text": "verba nova"}, "must not hold the words"),
            ({"reason": ""}, "needs its reason"),
            ({"citation": ""}, "needs the citation"),
            ({"status": "open"}, "withheld, published"),
            (published, "or must be withheld"),
            ({**published, "publication_basis": "public-domain"}, "or must be withheld"),
            ({**published, "publication_basis": qualified.BASIS}, qualified.BASIS),
            ({**published, "first_publication_year": 1920}, "need publication_basis public-domain"),
            ({"status": "published", "text": "verba"}, "integer first_publication_year"),
        ):
            with self.subTest(span=span), self.assertRaisesRegex(mass.MassHistoryError, reason):
                self.plan(self.amended(**span))

    def test_words_first_published_before_1931_may_be_printed(self):
        made = self.plan(self.amended(status="published", text="verba nova", first_publication_year=1920,
                                      publication_basis="public-domain"))
        self.assertEqual((2, 0), (made.steps[1].words_added, made.steps[1].withheld))

    def test_the_anchor_must_be_one_place(self):
        for after in ("manus", "verba quae non sunt", ""):
            with self.subTest(after=after), self.assertRaisesRegex(mass.MassHistoryError, "anchor words occur"):
                self.plan(self.amended(after=after))

    def later(self, *spans, **more):
        return use(*CHAIN[:2], state("1964", "1965-03-07", act="latin-missal/john", date_role="in-force", parent="1604",
                                     spans=[{"citation": "An instruction", **one} for one in spans]), **more)

    def changed(self, *spans):
        step = self.plan(self.later(*spans)).steps[1]
        return step.runs, step

    def test_a_change_of_one_notice_for_another_leaves_the_words_alone(self):
        row = self.amended()
        row["states"].append(state("1964", "1965-03-07", act="latin-missal/john", date_role="in-force", parent="1962", spans=[
            {**WITHHELD, "after": "", "replaces": "[withheld]", "citation": "An instruction, 1964"}]))
        step = self.plan(row).steps[-1]
        self.assertEqual((([], []), 1, ["canon/hanc-igitur"]), (step.runs, step.withheld, step.changed))

    def test_words_that_may_be_left_out_stand_in_brackets(self):
        runs, step = self.changed({"unit": "canon/hanc-igitur", "status": "bracketed", "words": "per christum … amen"})
        self.assertEqual((["(", ")"], []), runs)
        with self.assertRaisesRegex(mass.MassHistoryError, "brackets need"):
            self.changed({"unit": "canon/hanc-igitur", "status": "bracketed", "after": "accipias"})

    def test_an_omission_needs_no_new_word(self):
        self.assertEqual((([], ["iungit manus"]), 0), (lambda runs, step: (runs, step.withheld))(*self.changed(
            {"unit": "canon/hanc-igitur", "status": "omitted", "omits": "iungit manus"})))
        self.assertEqual([], self.changed({"unit": "canon/hanc-igitur", "status": "omitted", "omits": "quaesumus … accipias"})[0][0])
        self.assertEqual(["canon/supplices"], self.changed({"unit": "canon/supplices", "status": "omitted"})[1].removed)
        with self.assertRaisesRegex(mass.MassHistoryError, "brings no words"):
            self.changed({"unit": "canon/supplices", "status": "omitted", "text": "verba"})

    def test_a_prayer_may_move_and_keeps_its_words(self):
        runs, step = self.changed({"unit": "canon/supplices", "status": "moved", "stands_before": "canon/hanc-igitur"})
        self.assertEqual((([], []), 1), (runs, len(step.moved)))
        with self.assertRaisesRegex(mass.MassHistoryError, "stands_after or stands_before"):
            self.changed({"unit": "canon/supplices", "status": "moved"})

    def test_kept_words_must_be_in_the_text_before(self):
        put = {"unit": "canon/supplices", "status": "kept", "after": "haec perferri"}
        self.assertEqual(["per christum dominum nostrum"], self.changed({**put, "text": "Per Christum Dominum nostrum"})[0][0])
        with self.assertRaisesRegex(mass.MassHistoryError, "not in the text before"):
            self.changed({**put, "text": "verba nova"})

    def test_words_of_an_older_state_may_come_back(self):
        kept = {"unit": "canon/hanc-igitur", "status": "kept", "replaces": "tenens manus expansas", "text": "tenens ✠ manus extensas"}
        self.assertEqual((["✠", "extensas"], ["expansas"]), self.changed(kept)[0])  # 1570 has it; 1604 does not
        with self.assertRaisesRegex(mass.MassHistoryError, "is not in the text before"):
            self.changed({**kept, "text": "tenens manus apertas"})

    def test_a_new_prayer_may_stand_withheld_in_its_place(self):
        step = self.changed({"unit": "canon/nova", "status": "withheld", "reason": "no right", "stands_after": "canon/hanc-igitur"})[1]
        self.assertEqual((["canon/nova"], 1), (step.added, step.withheld))
        self.assertEqual(["canon/hanc-igitur", "canon/nova", "canon/supplices"], list(step.right.units))

    def test_a_notice_s_own_words_are_not_the_prayer_s(self):
        runs, step = self.changed({"unit": "canon/hanc-igitur", "status": "withheld", "replaces": "servitutis nostrae sed et cunctae",
                                   "citation": "Sed et cunctae", "reason": "servitutis nostrae"})
        self.assertEqual(([], ["servitutis nostrae sed et cunctae"], 1), (*runs, step.withheld))

    def test_the_notices_list_new_words_only(self):
        found = self.resolve(self.later({"unit": "canon/supplices", "status": "omitted"}))[1]
        self.assertEqual(b"", mass._span_notices(found))
        found = self.resolve(self.later({"unit": "canon/supplices", "status": "omitted"}, WITHHELD))[1]
        self.assertEqual(1, mass._span_notices(found).count(b"\n- "))
        self.assertIn(b"no rights basis is recorded", mass._span_notices(found))

    def test_a_state_in_force_later_than_its_act_says_so(self):
        made = self.plan(self.later({"unit": "canon/supplices", "status": "omitted"}))
        self.assertIn(b"In-force: 1965-03-07", made.commits[-1]["message"])

    def test_a_fork_keeps_both_lines(self):
        row = self.later({"unit": "canon/supplices", "status": "omitted"}, tip="1970")
        row["states"].append(state("1970", "1970", parent="1604", spans=[
            {"unit": "canon/hanc-igitur", "status": "omitted", "citation": "A missal"}], act="latin-missal/john", date_role="in-force"))
        made = self.plan(row)
        self.assertEqual({"mass/roman": "mass/roman/1970", "mass/roman-1964": "mass/roman/1964"}, made.branches)
        self.assertEqual("mass/roman/1604", made.steps[-1].left.tag)
        row["tip"] = "1604"
        with self.assertRaisesRegex(mass.MassHistoryError, "not the last state of a line"):
            self.plan(row)

    def test_an_act_beside_the_line_is_not_a_child(self):
        row = self.amended()
        row["states"][2]["act"] = "latin-missal/elsewhere"
        with self.assertRaisesRegex(mass.MassHistoryError, "the act graph"):
            self.plan(row)


class ActCommitTests(Fixture):
    """The act graph may carry the same text, along its own edges and with nothing claimed."""

    GRAPH = {"council": [], "pius": ["council"], "beside": ["pius"], "clement": ["pius"], "leo": ["clement"], "john": ["leo", "clement"]}

    def on_acts(self, graph=None, **last):
        third = state("1922", "1922", ["book-1635"], parent="1604", **{"printed_under": "latin-missal/john", **last})
        made = self.plan(use(*CHAIN[:2], third, on_act_commits=True, no_commit=[
            {"date": "1604", "act": "latin-missal/clement", "reason": "It also changed what nobody read."}]))
        return made, made.on_acts("latin-missal", graph or self.GRAPH)

    def test_each_act_holds_the_bytes_of_its_state_and_the_rest_carry_them(self):
        made, text = self.on_acts()
        files = {state.id: state.files() for state in made.home}
        self.assertEqual({"pius": files["1570"], "beside": files["1570"], "clement": files["1604"], "leo": files["1604"],
                          "john": files["1922"]}, {act: held for act, (held, _) in text.items()})

    def test_a_commit_without_a_read_text_claims_nothing(self):
        said = {act: "\n".join(notes) for act, (_, notes) in self.on_acts()[1].items()}
        self.assertIn("does not mean that nothing changed", said["leo"])
        self.assertIn("Mass-text-next: mass/roman/1922", said["leo"])
        self.assertNotIn("Mass-text-next", said["beside"])
        self.assertIn("this act is not said to have ordered it", said["john"])
        self.assertIn("Mass-text-unread: It also changed what nobody read.", said["clement"])

    def test_a_text_is_never_carried_over_an_edge_that_is_not_there(self):
        with self.assertRaisesRegex(mass.MassHistoryError, "the act graph brings mass/roman/1570"):
            self.on_acts({**self.GRAPH, "john": ["pius"]})

    def test_a_merge_takes_the_side_that_changed_and_refuses_two_that_did(self):
        made, text = self.on_acts({**self.GRAPH, "synod": ["pius", "clement"]})
        self.assertEqual(text["clement"][0], text["synod"][0])
        rows = [*CHAIN[:2], state("1922", "1922", ["book-1635"], parent="1570", printed_under="latin-missal/john")]
        made = self.plan(use(*rows, on_act_commits=True), receipts={**RECEIPTS, ("book-1635", "book-1570"): "three.json"})
        with self.assertRaisesRegex(mass.MassHistoryError, "its parents carry different texts"):
            made.on_acts("latin-missal", {"pius": [], "clement": ["pius"], "john": ["pius"], "synod": ["clement", "john"]})

    def test_without_the_key_the_act_commits_are_untouched(self):
        self.assertEqual({}, self.plan(use(*CHAIN[:2])).on_acts("latin-missal", self.GRAPH))


class OrdoUnitTests(Fixture):
    def units(self, **more):
        unit = {"unit_id": "u1", "slot": "introibo", "section": "preparation", "order": 1, "kind": "text",
                "text": "Introibo ad altare Dei.", "read_from": "page-image", "collated_on": "2026-12-23", **more}
        other = {**unit, "unit_id": "u2", "slot": "hanc-igitur", "section": "canon", "order": 2, "text": "aliud"}
        return {"states": [{"id": f"roman-{year}", "date": year, "witness_edition_id": f"edition.{year}", "units": [unit, other]}
                           for year in ("1570", "1604")]}

    def test_checked_units_join_the_state_and_do_not_replace_a_book(self):
        made = self.plan(use(*CHAIN[:2], sections=["preparation", "canon"]), ordo=self.units(),
                         edition_rights=lambda one: {"title": one})
        ordo = made.commits[0]["files"][mass.ORDO].decode()
        self.assertTrue(ordo.startswith("PREPARATION: Introibo\n    introibo ad altare dei\n"))
        self.assertNotIn("aliud", ordo)

    def test_a_state_is_found_by_its_witness_and_directions_inside_a_prayer_are_kept(self):
        held = self.units(segments=[{"kind": "rubric", "text": "Deinde dicit."}, {"kind": "text", "text": "Introibo ad altare Dei."}])
        held["states"][0]["units"][1].pop("segments")  # both states hold the same unit
        for one, book in zip(held["states"], ("book-1570", "book-1604")):
            one.update(id=f"another-name-{book}", witness_edition_id=f"edition.{book}")
        made = self.plan(use(*CHAIN[:2], sections=["preparation", "canon"]), ordo=held, edition_rights=lambda one: {"title": one})
        self.assertEqual(b"deinde dicit\nintroibo ad altare dei\n", made.commits[0]["files"]["preparation/introibo.txt"])

    def torn(self, later: str):
        held = self.units(text="Benedictus qui venit in nomine Domini, Hosanna in excelsis.")
        held["states"][1]["units"] = [{**held["states"][1]["units"][0], "text": later}, held["states"][1]["units"][1]]
        return self.plan(use(*CHAIN[:2], sections=["preparation", "canon"]), ordo=held, edition_rights=lambda one: {"title": one})

    def test_a_hole_in_the_leaf_is_not_a_change_in_the_mass(self):
        made = self.torn("⟨B⟩enedictus qui ⟨…⟩ Domini, Hos⟨…⟩ ⟨a stain⟩")
        old, new = (commit["files"] for commit in made.commits)
        self.assertEqual(old["preparation/introibo.txt"], new["preparation/introibo.txt"])
        self.assertNotIn("preparation/introibo", made.steps[0].changed)
        self.assertIn(b"Lost: preparation/introibo, the leaf is torn; not readable and carried from mass/roman/1570: "
                      b"venit in nomine; anna in excelsis", made.commits[1]["message"])
        self.assertIn(b"## Where the paper is lost", old["README.md"])

    def test_a_torn_unit_that_differs_elsewhere_is_not_compared(self):
        made = self.torn("Benedictus qui ⟨…⟩ Dei, Hosanna in excelsis.")
        self.assertFalse(any("preparation/introibo.txt" in commit["files"] for commit in made.commits))
        self.assertIn(b"introibo (the leaf is torn in 1604)", made.commits[0]["files"]["README.md"])

    LATER = {"id": "1922", "date": "1922", "parent": "1604", "printed_under": "latin-missal/john", "ordo_state": "later",
             "carries": ["canon"], "change": "A later printing", "shows": ["+meum"]}

    def later(self, **more):
        held = self.units()
        held["states"].append({"id": "later", "date": "1922", "witness_edition_id": "edition.1922", "units": [
            {**held["states"][0]["units"][0], "text": "Introibo ad altare Dei meum."},
            {**held["states"][0]["units"][0], "unit_id": "u9", "slot": "placeat", "section": "conclusion", "order": 9}]})
        for one in held["states"][:2]:
            one["units"] = one["units"] + [{**one["units"][0], "unit_id": "u9", "slot": "placeat", "section": "conclusion", "order": 9}]
        return self.plan(use(*CHAIN[:2], {**self.LATER, **more}, sections=["preparation", "canon", "conclusion"]), ordo=held,
                         edition_rights=lambda one: {"title": one})

    def test_a_section_nobody_read_is_carried_in_its_place_and_said_to_be(self):
        made = self.later()
        step, last = made.steps[-1], made.commits[-1]
        self.assertEqual((["preparation/introibo"], [], [], []), (step.changed, step.added, step.removed, step.moved))
        self.assertIn(b"Carried: canon, not read in this book; the text is that of mass/roman/1604", last["message"])
        self.assertIn(b"*canon* was not read in this book", last["files"]["README.md"])

    def test_a_book_printed_under_an_act_descends_from_it_and_credits_it_with_nothing(self):
        message = self.later().commits[-1]["message"].decode()
        self.assertIn("Printed under: act/latin-missal/john. The changes are not credited to it.", message)
        self.assertNotIn("\nAct: ", message)
        self.assertNotIn("Act-station:", message)
        with self.assertRaisesRegex(mass.MassHistoryError, "not both"):
            self.later(act="latin-missal/john", date="1962-11-13")
        with self.assertRaisesRegex(mass.MassHistoryError, "cannot carry"):
            self.later(carries=["preparation"])

    def test_a_unit_that_cannot_be_followed_is_not_shown_as_removed(self):
        held = self.units()
        held["states"][0]["units"] = held["states"][0]["units"] + [
            {**held["states"][0]["units"][0], "unit_id": "u3", "slot": "thanksgiving", "order": 3}]
        aside = [{"unit": "preparation/thanksgiving", "reason": "printed elsewhere in the later book"}]
        made = self.plan(use(*CHAIN[:2], sections=["preparation", "canon"], not_followed=aside), ordo=held,
                         edition_rights=lambda one: {"title": one})
        self.assertEqual([], made.steps[0].removed)
        self.assertIn(b"thanksgiving (printed elsewhere in the later book)", made.commits[0]["files"]["README.md"])

    def test_a_section_without_a_place_in_the_mass_is_refused(self):
        with self.assertRaisesRegex(mass.MassHistoryError, "does not say where in the Mass"):
            self.plan(use(*CHAIN[:2]), ordo=self.units(), edition_rights=lambda one: {"title": one})

    def test_an_edition_needs_a_copy_recorded_as_public_domain(self):
        import _eucharistic_texts as texts
        copy = {"edition_id": "edition.x", "rights_status": "public-domain", "rights_basis": "Printed 1604.",
                "rights_jurisdiction": "United States"}
        for change, cleared in (({}, True), ({"rights_status": "in-copyright"}, False), ({"rights_basis": ""}, False),
                                ({"rights_jurisdiction": "Italy"}, False), ({"edition_id": "edition.y"}, False)):
            library = SimpleNamespace(records={"artifact.x": SimpleNamespace(record_type="artifact", data={**copy, **change})})
            sources = SimpleNamespace(use=lambda _: {"record_type": "edition", "title": "Missale"})
            with self.subTest(change), mock.patch.object(texts, "_load_library", return_value=library), \
                    mock.patch.object(texts, "_Sources", return_value=sources):
                if cleared:
                    self.assertEqual(["artifact.x"], mass._public_domain_edition(Path("."), "edition.x")["artifacts"])
                else:
                    with self.assertRaisesRegex(mass.MassHistoryError, "public domain"):
                        mass._public_domain_edition(Path("."), "edition.x")

    def test_unread_or_uncleared_units_are_refused(self):
        def refuse(edition):
            raise mass.MassHistoryError("no copy is recorded as public domain")
        for more, rights, reason in (
            ({"read_from": "ocr"}, lambda one: {"title": one}, "page-image"),
            ({"collated_on": "soon"}, lambda one: {"title": one}, "ISO date"),
            ({"kind": "note"}, lambda one: {"title": one}, "text or rubric"),
            ({"segments": [{"kind": "text", "text": "Introibo ad altare."}]}, lambda one: {"title": one}, "same words"),
            ({"segments": [{"kind": "note", "text": "a stain"}]}, lambda one: {"title": one}, "every segment"),
            ({}, None, "rights lookup"),
            ({}, refuse, "public domain"),
        ):
            with self.subTest(more=more), self.assertRaisesRegex(mass.MassHistoryError, reason):
                self.plan(use(*CHAIN[:2]), ordo=self.units(**more), edition_rights=rights)


    def test_a_book_is_folded_by_its_own_rules(self):
        held = self.units(text="Quesumus Domine.")
        held["states"][1]["units"] = [{**held["states"][1]["units"][0], "text": "quaesumus domine"}, *held["states"][1]["units"][1:]]
        form = {"id": mass.FORM_ID, "e_for_ae": [{"books": ["roman-1570"], "words": ["quaesumus"]}]}
        rows = use(*CHAIN[:2], sections=["preparation", "canon"])
        for e_for_ae, changed in ((form["e_for_ae"], False), ([], True)):
            data = {"comparison_form": {**form, "e_for_ae": e_for_ae}, "default_use": "roman", "uses": [rows]}
            states = mass.resolve(data, self.root, {name: payload(texts) for name, texts in TEXTS.items()}, RECEIPTS, ACTS,
                                  ordo=held, edition_rights=lambda one: {"title": one})[0]["roman"]
            self.assertEqual(changed, "preparation/introibo" in mass.compare(*states).changed)


class CueTests(Fixture):
    """A book that prints the first words of a prayer has the whole prayer said."""

    FULL = "Dicit. Iudica me Deus, et discerne causam meam: ab homine iniquo erue me. Gloria Patri."

    def books(self, *texts, **more):
        """One state for each text, in books that print nothing else but one shared prayer."""
        held = {f"cue-{number}": {"iudica": text, "oremus": "Oremus. Dicit psalmum."} for number, text in enumerate(texts)}
        for name in held:
            (self.root / mass.BOOKS / f"{name}.json").write_text((self.root / mass.BOOKS / "book-1570.json").read_text())
        rows = [state(str(number), str(1500 + number), [f"cue-{number}"], **more.get(f"s{number}", {})) for number in range(len(texts))]
        with mock.patch.dict(TEXTS, held):
            return self.plan(use(*rows))

    def cue(self, **more):
        return {"cues": [{"unit": "canon/iudica", **more}]}

    def test_the_fuller_later_book_adds_nothing(self):
        made = self.books("Dicit. Iudica me deus. etc.", self.FULL, s0=self.cue(after="iudica me deus"))
        self.assertEqual([], made.steps[0].changed)
        self.assertIn(b"Cue: canon/iudica, the book prints only a part and leaves the rest to memory; the rest is written out "
                      b"from mass/roman/1: et discerne causam", made.commits[0]["message"])
        self.assertIn(b"## Where the book prints a cue", made.commits[0]["files"]["README.md"])

    def test_without_the_mark_the_same_book_reads_as_an_addition(self):
        self.assertEqual(["canon/iudica"], self.books("Dicit. Iudica me deus.", self.FULL).steps[0].changed)

    def test_a_short_form_may_stand_for_the_rest(self):
        cue = self.cue(after="erue me", prints="Gl. P.")
        self.assertEqual([], self.books(self.FULL.replace("Gloria Patri", "Gl. P"), self.FULL, s0=cue).steps[0].changed)
        with self.assertRaisesRegex(mass.MassHistoryError, "where the cue says it stops"):
            self.books(self.FULL, self.FULL, s0=cue)

    def test_a_difference_beside_the_gap_is_still_a_change(self):
        made = self.books("Sacerdos dicit. Iudica me deus, gloria patri.", self.FULL,
                          s0=self.cue(after="iudica me deus", before="gloria patri"))
        self.assertEqual(([], ["sacerdos"]), made.steps[0].runs)

    def test_the_book_s_own_end_and_a_later_direction_are_kept_apart(self):
        made = self.books("Dicit. Iudica me deus et osculatur altare.", self.FULL,
                          s0=self.cue(after="iudica me deus", ends_with="erue me", without=["ab homine iniquo"]))
        self.assertEqual("dicit iudica me deus et discerne causam meam erue me et osculatur altare",
                         " ".join(made.commits[0]["files"]["canon/iudica.txt"].decode().split()))

    def test_the_state_before_is_asked_first_and_another_use_may_be_named(self):
        first, last = self.FULL, self.FULL.replace("iniquo", "doloso")
        made = self.books(first, "Dicit. Iudica me deus.", last, s1=self.cue(after="iudica me deus"))
        self.assertEqual([[], ["canon/iudica"]], [step.changed for step in made.steps])
        made = self.books(first, "Dicit. Iudica me deus.", last, s1=self.cue(after="iudica me deus", words_of="roman/2"))
        self.assertEqual([["canon/iudica"], []], [step.changed for step in made.steps])
        with self.assertRaisesRegex(mass.MassHistoryError, "names no other state"):
            self.books(first, "Dicit. Iudica me deus.", s1=self.cue(after="iudica me deus", words_of="gallican/1"))

    def test_a_cue_that_nobody_can_write_out_is_compared_nowhere(self):
        made = self.books("Dicit. Iudica me deus.", "Aliud.", s0=self.cue(after="iudica me deus"))
        self.assertEqual([], made.steps[0].changed + made.steps[0].added + made.steps[0].removed)
        self.assertIn(b"iudica (0 prints a cue, and no state here has its words)", made.commits[0]["files"]["README.md"])

    def test_a_prayer_ordered_and_not_printed_is_not_missing(self):
        held = {"cue-0": {"oremus": "Oremus. Dicit psalmum."}, "cue-1": {"oremus": "Oremus. Dicit psalmum.", "iudica": self.FULL}}
        for name in held:
            (self.root / mass.BOOKS / f"{name}.json").write_text((self.root / mass.BOOKS / "book-1570.json").read_text())
        ordered = {"directed": "dicit psalmum", "stands_after": "canon/oremus"}
        for cue, added in ((self.cue(**ordered), []), ({}, ["canon/iudica"])):
            with mock.patch.dict(TEXTS, held):
                made = self.plan(use(state("0", "1500", ["cue-0"], **cue), state("1", "1501", ["cue-1"])))
            self.assertEqual(added, made.steps[0].added)
        with mock.patch.dict(TEXTS, held), self.assertRaisesRegex(mass.MassHistoryError, "the book's own words"):
            self.plan(use(state("0", "1500", ["cue-0"], **self.cue(**{**ordered, "directed": "dicit hymnum"})), state("1", "1501", ["cue-1"])))

    def test_a_cue_must_say_where_the_book_stops(self):
        for cue, reason in (({}, "needs `after` or `before`"), ({"after": "iudica nos"}, "needs `after` or `before`"),
                            ({"after": "iudica me"}, "where the cue says it stops")):
            with self.subTest(cue), self.assertRaisesRegex(mass.MassHistoryError, reason):
                self.books("Dicit. Iudica me deus.", self.FULL, s0=self.cue(**cue))


class BoundedBookTests(Fixture):
    """A book read in some sections takes nothing from its neighbours and is not said to lack anything."""

    def plan_with(self, **more):
        both = lambda name: [{"id": name, "slots": {"canon/hanc-igitur": ["hanc-igitur"], "communion/supplices": ["supplices"]}}]
        part = [{"id": "book-1604", "slots": {"canon/hanc-igitur": ["hanc-igitur"]}}]
        return self.plan(use(state("1484", "1484", both("book-1570")), state("1550", "1550", part, bounded=True, **more),
                             state("1553", "1553", both("book-1635"), shows=["+expansas"]), sections=["canon", "communion"]))

    def test_it_is_compared_only_in_what_was_read(self):
        made = self.plan_with()
        self.assertEqual([("1484", "1550"), ("1484", "1553"), ("1550", "1553")], [(s.left.id, s.right.id) for s in made.steps])
        self.assertEqual([[], [], []], [step.removed + step.added for step in made.steps])
        self.assertEqual(["-- canon", "-- ORDO-MISSAE.txt", "-- canon"],
                         [step.command[step.command.index("-- "):] for step in made.steps])
        self.assertIn("communion/supplices.txt", made.commits[0]["files"])
        self.assertNotIn("communion/supplices.txt", made.commits[1]["files"])
        self.assertIn(b"Bounded: only canon was read in this book. The rest of it is not said to be missing.", made.commits[1]["message"])

    def test_the_reader_s_own_command_shows_the_same(self):
        repo, _ = self.publish(self.plan_with())
        shown = self.git(repo, *self.plan_with().steps[0].command.split()[1:])
        self.assertIn("expansas", shown)
        self.assertNotIn("supplices", shown)

    def test_it_stands_beside_the_line(self):
        with self.assertRaisesRegex(mass.MassHistoryError, "no parent and no child"):
            self.plan_with(parent="1484")

    def test_uses_are_compared_in_the_sections_both_have(self):
        states = self.plan_with().commits
        whole, part = states[0]["state"], states[1]["state"]
        self.assertEqual((("canon",), []), (mass.compare(part, whole).shared, mass.compare(part, whole).added))


class BookWithoutActTests(Fixture):
    def test_a_book_may_stand_where_no_act_is_known(self):
        made = self.plan(use(state("1484", "1484", ["book-1570"]), state("1532", "1532", ["book-1604"], shows=["+expansas"])))
        message = made.commits[1]["message"].decode()
        self.assertIn("Act: none recorded. This state is a book, and no act is said to stand behind it.", message)
        self.assertNotIn("Act-station", message)
        self.assertFalse(made.steps[0].ancestry)
        self.assertEqual({}, made.on_acts("latin-missal", {"pius": []}))


class OneAccountTests(Fixture):
    """The act graph says which act changed what. The Mass text may not say otherwise."""

    def slice(self, *departures, **more):
        units = [{"id": f"ordo.canon.{slot}", "slot": slot, "mass": "ordo-missae"} for slot in ("hanc-igitur", "supplices", "populi")]
        rows = [{"basis": "The two books.", **one, "unit": f"ordo.canon.{one['unit']}"} for one in departures]
        acts = [{"id": "pius", "date": "1570-07-14", "title": "Pius"},
                {"id": "clement", "date": "1604-07-07", "title": "Clement", "parents": ["pius"]},
                {"id": "code", "date": "1960-07-26", "title": "Code", "parents": ["clement"]},
                {"id": "john", "date": "1962-11-13", "title": "John", "parents": ["code"]},
                {"id": "later", "date": "1964-09-26", "title": "Later", "parents": ["john"]}]
        self.acts = mass.Acts({"latin-missal": {"acts": acts, "units": units, "departures": rows}})
        last = state("1962", "1962-11-13", act="latin-missal/john", parent="1604", spans=more.pop("spans", [
            {"unit": "canon/supplices", "status": "omitted", "citation": "A decree"}]))
        return self.plan(use(*CHAIN[:2], last, agrees_with="latin-missal/ordo-missae", **more))

    CLEMENT = {"act": "clement", "kind": "replaced", "unit": "hanc-igitur", "text": "Hanc igitur oblationem. Amen."}
    JOHN = {"act": "john", "kind": "absent", "unit": "supplices"}

    def test_the_message_gives_the_graph_s_account(self):
        made = self.slice(self.CLEMENT, {**self.JOHN, "note": "It is no longer said."},
                          {"act": "john", "kind": "replaced", "unit": "populi", "note": "The people answer Amen."})
        message = made.commits[-1]["message"].decode()
        self.assertIn("What the act graph says of it:\n  absent: ordo.canon.supplices\n"
                      "  ordo.canon.supplices: It is no longer said.\n"
                      "  ordo.canon.populi, replaced, not drawn: The people answer Amen.\n", message)

    def test_a_change_given_to_another_act_is_refused(self):
        with self.assertRaisesRegex(mass.MassHistoryError, "changes canon/supplices, and the act graph gives that to later"):
            self.slice({**self.JOHN, "act": "later"}, no_commit=[{"act": "latin-missal/later"}])

    def test_a_change_the_graph_has_must_be_drawn(self):
        for row, reason in (({**self.JOHN, "unit": "hanc-igitur"}, "john make ordo.canon.hanc-igitur absent, and this diff does not show it"),
                            ({**self.CLEMENT, "kind": "absent"}, "clement make ordo.canon.hanc-igitur absent"),
                            ({**self.CLEMENT, "text": "Hanc oblationem mundam"}, "words that this state does not have"),
                            ({"act": "john", "kind": "added", "unit": "populi", "text": "Amen."}, "does not have it")):
            with self.subTest(row=row), self.assertRaisesRegex(mass.MassHistoryError, reason):
                self.slice(row, self.JOHN)

    def test_an_act_passed_over_is_refused_or_named(self):
        code = {"act": "code", "kind": "replaced", "unit": "populi", "note": "A shorter form."}
        with self.assertRaisesRegex(mass.MassHistoryError, "neither a state nor `no_commit` names it"):
            self.slice(self.JOHN, code)
        made = self.slice(self.JOHN, code, no_commit=[{"act": "latin-missal/code"}])
        self.assertIn(b"- 1960-07-26, `act/latin-missal/code`: A shorter form.", made.commits[0]["files"]["README.md"])
        with self.assertRaisesRegex(mass.MassHistoryError, "do not give another"):
            self.slice(self.JOHN, code, no_commit=[{"act": "latin-missal/code", "reason": "Something else."}])
        with self.assertRaisesRegex(mass.MassHistoryError, "needs a state of its own"):
            self.slice(self.JOHN, {**code, "unit": "hanc-igitur"}, no_commit=[{"act": "latin-missal/code"}])

    def test_a_change_without_a_known_act_is_shown_and_credited_to_none(self):
        row = {"act": "code", "kind": "unrecorded", "unit": "supplices", "note": "No act is known for it."}
        self.assertIn(b"ordo.canon.supplices, no act known: No act is known for it.", self.slice(row).commits[-1]["message"])
        with self.assertRaisesRegex(mass.MassHistoryError, "this diff does not show it"):
            self.slice({**row, "unit": "hanc-igitur"})

    def test_a_unit_printed_inside_another_is_found_there(self):
        row = {"act": "clement", "kind": "added", "unit": "populi", "text": "iungit manus"}
        made = self.slice(row, self.JOHN, slice_units={"ordo.canon.populi": "canon/hanc-igitur"})
        self.assertIn(b"added: ordo.canon.populi", made.commits[1]["message"])


class TrackedInventoryTests(unittest.TestCase):
    """The real inventory, against the records it cites. No text is loaded."""

    def test_every_state_names_a_checked_text_an_act_and_a_proved_parent(self):
        history = tomllib.loads((ROOT / mass.HISTORY).read_text())
        parents = {(row["id"], one["version_id"]) for row in history["text_versions"] for one in row["parents"]}
        versions = {row["id"] for row in history["text_versions"]}
        acts = mass.Acts.load(ROOT)
        self.assertLessEqual(set(mass.required_texts(INVENTORY)), versions)
        for row in INVENTORY["uses"]:
            states = {one["id"]: one for one in row["states"]}
            names = {key: [mass._text_row(row, text)["id"] for text in one.get("texts", [])] for key, one in states.items()}
            for key, one in states.items():
                with self.subTest(state=f"{row['id']}/{key}"):
                    if one.get("act"):
                        act = acts.get(one["act"], key)
                        if one.get("date_role", "act") == "act":
                            self.assertEqual(str(act["date"]), one["date"])
                    if one.get("parent"):
                        elder = states[one["parent"]]
                        by_graph = acts.descends(one.get("act") or one["printed_under"], elder.get("act") or elder["printed_under"])
                        for text in names[key]:
                            self.assertTrue(by_graph or any((text, older) in parents for older in names[one["parent"]]), text)
                        self.assertTrue(by_graph or not one.get("spans"))
                    for span in one.get("spans", []):
                        self.assertEqual([], mass._span_problems(span))
                    self.assertNotIn("TODO", one["change"])

    def test_the_roman_line_is_one_line_of_acts(self):
        row = next(one for one in INVENTORY["uses"] if one["id"] == INVENTORY["default_use"])
        acts = mass.Acts.load(ROOT)
        self.assertEqual([None, *(one["id"] for one in row["states"][:-1])], [one.get("parent") for one in row["states"]])
        named = {one["act"] for key in ("states", "no_commit") for one in row.get(key, []) if one.get("act")}
        told = {mass._act_of(row, one) for one in mass._departures(row, acts) if one["kind"] != "unrecorded"}
        self.assertLessEqual(told, named)
        known = {unit for (name, unit) in acts.places if name == "latin-missal"}
        self.assertLessEqual(set(row.get("slice_units", {})), known)

    def test_comparisons_name_states_of_two_uses(self):
        known = {f"{row['id']}/{one['id']}" for row in INVENTORY["uses"] for one in row["states"]}
        for row in INVENTORY["comparisons"]:
            self.assertLessEqual({row["left"], row["right"]}, known)
            self.assertNotEqual(row["left"].split("/")[0], row["right"].split("/")[0])


if __name__ == "__main__":
    unittest.main()
