# Scope, Status, and Rights Boundary — Magnificat Icon Asset

## Scope and Repository Role

- **Owner path:** `src/gemini/theology/mariology/magnificat-icon/`
- **Provider:** `gemini`
- **Asset kind:** Standalone sacred-art icon and supporting theological/iconographic research dossier.
- **Publication-schema status:** This directory intentionally contains no `main.tex` or `publication.toml` and is not registered as a LaTeX monograph or Marian-prayer print publication under `src/common/document-schemas/registry.toml`. It supplies a self-contained sacred icon (`artwork/magnificat-icon.png`), reader guide (`README.md`), and research/audit records (`research/`) ready for standalone contemplation or future inclusion in a full publication leaf if commissioned.

## Evidentiary Boundaries

- **Local repository witnesses verified on disk:**
  - `src/sources/bibles/clementine-vulgate/chapters/Luke/1.json` (Luke 1:35, 41–55) and `chapters/John/2.json` (John 2:1–11)
  - `src/sources/bibles/douay-rheims/chapters/Luke/1.json` (Luke 1:35, 41–55), `chapters/Luke/2.json` (Luke 2:22–35), and `chapters/John/2.json` (John 2:1–11)
  - `src/sources/works/ambrose/expositio-evangelii-secundum-lucam/editions/1902-csel-32-4-schenkl/passages/ambrose-expositio-lucae-2.26.toml`
  - `src/sources/works/ambrose/expositio-evangelii-secundum-lucam/editions/2026-09-05-latin-migne-corpus-corporum-web/artifacts/wikisource-liber-ii-4084596e/liber-02.wiki` (Book II, §§5–6, 22–23, 26–27, 38, 56, 83–95)
  - `src/sources/works/thomas-aquinas/catena-aurea-in-lucam/editions/1843-1865-english-oxford-composite-ia/passages/ambrose-on-luke-1-46-47.toml`
  - `src/sources/works/thomas-aquinas/catena-aurea-in-lucam/editions/1843-1865-english-oxford-composite-ia/passages/bede-on-luke-1-47.toml`
  - `src/sources/works/thomas-aquinas/catena-aurea-in-lucam/editions/1843-1865-english-oxford-composite-ia/artifacts/ocr-1455eb5f/source.txt` (lines 2242–2755, 4526–4679, treated explicitly as uncollated OCR/Catena witness where not backed by a separate checked passage record)
  - `src/sources/works/thomas-aquinas/catena-aurea-in-matthaeum/editions/1842-english-oxford-ccel/passages/jerome-on-matthew-1-19.toml`, `03-16-16.toml`, and `03-17-17.toml`
  - Local museum icon passage witnesses under `src/sources/works/byzantine-and-christian-museum/`, `src/sources/works/icon-museum-and-study-center/`, `src/sources/works/walters-art-museum/`, and `src/sources/works/metropolitan-museum-of-art/`
- **External scholarly research:** Greek NA28/LXX philology, patristic and medieval texts outside `src/sources/` (Origen *Homilies on Luke* 8, St. Basil *De Spiritu Sancto* 9.23 and 16.38, St. Augustine *De sancta virginitate* 3, St. John Damascene *De Fide Orthodoxa* I.8 and III.12, St. Thomas Aquinas *Summa Theologiae*, Martin Luther's 1521 *Magnificat* commentary, Byzantine Akathist and 9th Ode texts, magisterial and modern theological witnesses, and art-historical works) are cited transparently as external research distinct from local repository-verified records. Contested attributions (such as the Old Georgian *Life of the Virgin* attributed to Maximus the Confessor and the common misattribution of *sicut sol per vitrum* solely to Bernard of Clairvaux) are flagged explicitly.
- **Iconographic status:** The icon (`artwork/magnificat-icon.png`) is original project-created sacred art grounded in Catholic and Eastern Christian theological and iconographic canons; it claims no ecclesiastical approval, liturgical promulgation, or historical portraiture.

## Rights and Licensing

- Original project-authored artwork (`artwork/magnificat-icon.png`) and original explanatory and research prose in this directory are released under **CC BY 4.0** per the repository `LICENSE`, subject to the exclusions in `THIRD_PARTY.md`.
- Quoted Scripture (Clementine Vulgate, Douay-Rheims Challoner), public-domain patristic and 19th-century translations (CSEL, Migne, Oxford *Catena Aurea*), and cited third-party scholarly or magisterial texts remain under their own public-domain or copyright status and are not relicensed by this repository.
