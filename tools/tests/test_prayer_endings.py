"""The short ending of a prayer opens the whole, in the words of the published table."""
import json
from pathlib import Path
import shutil
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[2]
TABLE = ROOT / ("src/sources/works/francis-xavier-lasance/the-new-roman-missal/editions/benziger-revised-1945/"
                "artifacts/resume-orations-conclusion-table-2026-10-23-7dbb4a25/conclusions.json")
PROBE = """
const vm = require('node:vm'), fs = require('node:fs');
const window = {location: {search: '', href: 'https://example.test/'}};
vm.runInNewContext(fs.readFileSync(process.argv[1], 'utf8'), {window, console, URL, URLSearchParams});
const asked = JSON.parse(fs.readFileSync(0, 'utf8'));
console.log(JSON.stringify(asked.map(row => window.Triptych.shortEnding(...row))));
"""


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class PrayerEndings(unittest.TestCase):
    def endings(self, *rows):
        run = subprocess.run(["node", "-e", PROBE, str(ROOT / "src/web/browser/shared/browser-core.js")],
                             input=json.dumps(rows), capture_output=True, text=True, check=True)
        return json.loads(run.stdout)

    def test_the_wording_is_that_of_the_table(self):
        table = {row["key"]: row for row in json.loads(TABLE.read_text(encoding="utf-8"))["formulas"]}
        for key, latin in (("through-our-lord", "Oremus. Per\nD\u00f3minum nostrum."),
                           ("through-the-same", "Oremus. Per e\u00fandem D\u00f3minum."),
                           ("who-with-thee", "Oremus. Qui tecum vivit et regnat in\nunitate."),
                           ("who-livest", "Oremus. Qui vivis et regnas.")):
            with self.subTest(key):
                la, en = self.endings([latin, "la"], ["Hear Thy people. " + table[key]["short_english"], "en", latin])
                self.assertEqual(la, {"start": 8, "whole": table[key]["full_latin"]})
                self.assertEqual(en, {"start": 17, "whole": table[key]["full_english"]})

    def test_nothing_opens_where_the_ending_is_another_or_already_whole(self):
        self.assertEqual(self.endings(
            ["Hear Thy people. Through our Lord.", "en", "Per eundem Dominum."],
            ["Hear your people. Through our Lord.", "en", "Per Dominum."],
            ["Per Dominum nostrum in unitate ejusdem.", "la"],
            ["Per omnia saecula saeculorum. Amen.", "la"],
            ["Escucha a tu pueblo. Por nuestro Se\u00f1or.", "es"],
        ), [None] * 5)


if __name__ == "__main__":
    unittest.main()
