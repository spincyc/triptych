# Liturgical Calendar iCalendar (`.ics`) Companion Data

This provider-neutral directory holds the canonical inputs that `tools/calendar-ics`
and `scripts/_calendar_ics.py` combine with `tools/calendar-days` and
`src/web/browser/liturgy/assembly-model.js` to produce yearly and 10-year
iCalendar (`.ics`) feeds for the **Roman Missal, 1962 typical edition**
(`roman-1962`) and the **Roman Missal, 2002 third typical edition, 2008 emended
reprint** (`postconciliar`).

## Files

- `calendar-links.yaml` (`triptych-calendar-ics-links/v1`): maps every
  non-seasonal and major movable celebration key in `roman-1962` and
  `postconciliar` to its canonical subject ID(s), neutral English display title
  (for 1962 Latin entries, preserving the Latin title from `propers.yaml` in the
  event body), and meditation category.
- `subjects/00-movable-mysteries.yaml` and `subjects/01-january.yaml` through
  `subjects/12-december.yaml` (`triptych-calendar-ics-subjects/v1`): one
  canonical entry per unique saint or liturgical mystery across both calendars
  (concise dates, source-grounded biographical or feast blurb in Triptych's
  Catholic editorial voice, and published source references).
- `meditations/01-advent.yaml` through
  `meditations/10-saints-doctors-monks-virgins.yaml`
  (`triptych-calendar-ics-meditations/v1`): short public-domain meditations from
  Church Fathers, saints, Doctors of the Church, and renowned spiritual authors,
  extracted verbatim from tracked historical public-domain English texts under
  `src/sources/works/`.

## Invariants and Rights Boundary

1. **Single calendar and precedence authority.** No calendar arithmetic or
   rubrical precedence is duplicated here; `scripts/_calendar_ics.py` resolves
   every date through `tools/calendar-days` and `assembly-model.js`.
2. **Verbatim public-domain quotations.** Every entry in `meditations/*.yaml`
   names its exact tracked `source_path` under `src/sources/works/` whose
   `artifact.toml` declares `storage = "tracked"` and
   `rights_status = "public-domain"`, excluding AI-generated translations.
   `tools/calendar-ics check` and `tools/tests/test_calendar_ics.py` verify that
   every meditation text matches its source file verbatim.
3. **License boundary.** Original biographical and feast blurbs in
   `subjects/*.yaml` are Triptych prose (CC BY 4.0); historical quotations in
   `meditations/*.yaml` remain in the public domain and are not relicensed.
4. **Finding-aid advisory.** Generated `.ics` feeds are computed finding aids
   for the General Roman Calendar, not official annual *Ordines*; postconciliar
   territorial transfer profiles (`universal`, `sunday-transfers`, and custom
   `--territory` selections) are always labeled explicitly.
