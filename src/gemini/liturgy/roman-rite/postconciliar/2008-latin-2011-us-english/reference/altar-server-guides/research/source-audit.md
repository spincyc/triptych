# Source Audit — Postconciliar Roman Rite Altar Server Guides

## Verification Summary

| Audit Domain | Primary Sources Consulted | Status | Notes |
| --- | --- | --- | --- |
| Postures & Gestures | GIRM (2002 LA / 2011 US EN emended 2021) nn. 42–43, 274–277 | Verified | Strictly two bow grades (`275a` head, `275b` profound); entrance/exit tabernacle genuflection only; cross/candle bearers bow head only; U.S. kneeling from after Sanctus through Great Amen and after Lamb of God until Communion; bow of head before receiving Communion (`160 US`). |
| Simple Mass (`SM-001`–`SM-038`) | GIRM nn. 98–100, 115–169, 192–193; *Redemptionis Sacramentum* nn. 93, 119; USCCB *Guidelines for Altar Servers* | Verified | Two-server model (`S1`/`S2`) + single-server fallback in Trainer Manual; Communion paten noted as commendable parish option (RS 93); lay servers strictly barred from purifying sacred vessels (GIRM 192–193, RS 119). |
| Sung Parish Mass (`SP-001`–`SP-044`) | GIRM nn. 115–169, 276–277; Elliott (2005) traffic control | Verified | Explicit without-incense base route and with-incense branch (3x2 swings for gifts/cross/priest/people/Host/Chalice, GIRM 277). |
| Solemn Mass with a Deacon (`SD-001`–`SD-052`) | GIRM nn. 171–186, 199–251; *Caeremoniale Episcoporum* (1984); Elliott (2005) | Verified | Deacon's proper offices (Book of the Gospels, Gospel proclamation, altar vessel preparation, incensing celebrant and people, vessel purification, dismissal) clearly preserved as handoffs; concelebration adjustments noted (`GIRM 199–251`). |
| Liturgical-Text Rights | `guidance/liturgical-text-publication-policy.md` §3.4, §5, §8; automated ICEL check in `scripts/document_schema_checks/liturgy.py` | Verified | Zero verbatim 2010/2011 ICEL English text and zero post-1929 copyrighted Latin new matter; optional Latin dialogues verified against `mame-1922`, `pustet-1862`, and `desclee-1889`. |
| Artwork Provenance | 12 original monochrome graphite plates generated via `gemini-3.1-flash-image` and normalized to 8-bit grayscale PNG | Verified | Visually inspected plate by plate (`pc-12` regenerated to place Deacon at priest's right with 6 symmetrical candles and smooth liturgical wax torches; `pc-03` accurately captioned as Recessional Procession); all 12 pass `tools/artwork-library check`. |
| Independence | 100% original Gemini prose, TikZ diagrams, and monochrome graphite plates | Verified | Zero text or imagery imported from GPT or Claude directories. |
