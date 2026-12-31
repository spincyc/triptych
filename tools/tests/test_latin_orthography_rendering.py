"""Latin prayers must be drawn with the letters the sources hold.

EB Garamond's Latin `locl` rule draws u as v on lang="la" text, so a correct
source (quaesumus) reached the page as qvaesvmvs. Only a rendered measurement
sees that: the DOM text was right throughout. The font faces switch the rule
off, but Chromium 159 passes over that, so each style that sets font features
has to switch it off as well.
"""
from __future__ import annotations

from pathlib import Path
import re
import unittest

try:
    from ._cdp_drive import act, drive, wait
except ImportError:
    from _cdp_drive import act, drive, wait

ROOT = Path(__file__).resolve().parents[2]
SITE_CSS = "release/public-alpha/assets/site.css"
STYLES = ("", 'font-feature-settings:"smcp" 1,"locl" 0', "font-variant-caps:small-caps", "font-style:italic")
WEIGHTS = (400, 500, 600, 700)

PROBE = """(async()=>{
  const rows=[];
  for (const weight of %s) for (const style of %s) for (const text of ['uuuu','UUUU','jjjj','quaesumus']) {
    const width=async lang=>{
      const span=document.createElement('span');
      span.lang=lang; span.textContent=text;
      span.style.cssText='position:absolute;white-space:pre;font-size:100px;font-family:"EB Garamond";font-weight:'+weight+';'+style;
      document.body.append(span);
      await document.fonts.load((style.includes('italic')?'italic ':'')+weight+' 100px "EB Garamond"',text);
      const measured=span.getBoundingClientRect().width; span.remove(); return measured;
    };
    const la=await width('la'), en=await width('en');
    if (Math.abs(la-en)>0.05) rows.push([weight,style,text,la,en]);
  }
  return {rows, loaded:[...document.fonts].filter(f=>f.family.includes('EB Garamond')&&f.status==='loaded').length};
})()"""


class LatinOrthographyRenderingTests(unittest.TestCase):
    def test_every_style_that_sets_font_features_keeps_latin_letters(self) -> None:
        sheets = [ROOT / SITE_CSS, *sorted((ROOT / "src/web/browser").rglob("*.css"))]
        said = [(sheet.relative_to(ROOT).as_posix(), value.strip())
                for sheet in sheets
                for value in re.findall(r"font-feature-settings:([^;}]+)", sheet.read_text(encoding="utf-8"))]
        self.assertGreater(len(said), 10)
        self.assertEqual([one for one in said if '"locl" 0' not in one[1]], [])

    def test_latin_text_keeps_its_own_letters_in_every_weight(self) -> None:
        fonts = {f"assets/{name}": f"release/public-alpha/assets/{name}"
                 for name in re.findall(r'url\("(fonts/[^"]+)"\)', (ROOT / SITE_CSS).read_text(encoding="utf-8"))}
        seen = drive({
            "responses": {"page.html": '<!doctype html><html lang="en"><meta charset="utf-8">'
                          '<link rel="stylesheet" href="assets/site.css"><body></body></html>'},
            "files": {"assets/site.css": SITE_CSS, **fonts},
            "acts": [{"do": "navigate", "url": "/page.html"}, wait("document.readyState==='complete'"),
                     act(PROBE % (list(WEIGHTS), list(STYLES)), "latin")],
        })["latin"]
        self.assertGreaterEqual(seen["loaded"], 4, "the measurement needs the site's own font")
        self.assertEqual(seen["rows"], [], "Latin text is drawn with different letters")


if __name__ == "__main__":
    unittest.main()
