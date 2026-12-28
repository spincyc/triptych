# Locating Augustine in the fifth volume of the first NPNF series

On 28 December 2026 the check of the [volume inventory](../../../src/sources/inventories/source-containment-v1.toml#L1006-L1012)
identified a missing constituent. The [segment](../../../src/sources/works/augustine/de-spiritu-et-littera/editions/2026-09-17-ccel-web/segments/book-1.toml)
already covered *On the Spirit and the Letter*. In the [CCEL text](../../../src/sources/works/nicene-and-post-nicene-fathers/series-1-volume-5/editions/2026-09-17-ccel-web/artifacts/ccel-text-bf3dd167/source.txt#L12045-L15507)
the book addressed to Marcellinus runs through chapter 66 and note 1120
at line 15502. *On Nature and Grace* starts at 15507. The addition in
`d12fb21b1f` records the whole treatise. The inventory of the volume
remains partial. The containment check passed with 8,387 constituents.

## Where the evidence matters

The [English U.S. study for Lent V](../../../src/gpt/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s15-fifth-sunday-of-lent-year-b/research/source-dispositions.toml#L480-L487)
alone among these twenty studies takes three passages from the treatise.
The source distinguishes Peter Holmes, translator, from Benjamin
B. Warfield, reviser. In chapters 35–36 (lines 13585–13607 and
13625–13649), Augustine reads Jeremiah 31:32–33 with Paul on the
Spirit and charity. On verses 33–34, chapter 39 (13739–13763)
explains why preaching continues until we see God. The reviewer
checked the excerpts in their context, including the distinction
kept in the [synthesis](../../../src/gpt/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s15-fifth-sunday-of-lent-year-b/sections/synthesis-05-commentary.tex#L169-L195).
The search of the eighteen ranges and the three Psalm checks returned
the same results. The homily draws separately on the Tractates on John.

## Scope of the second reading

Each row below had a separate independent reader for this correction.
The readers used the final research and web packets, the current sources,
the study Markdown and the relevant companion texts. The question was
whether identifying the constituent altered any admission, deferral,
interpretation, selection or attribution. The [workflow records](CYCLES.md)
retain the decisions for the versions actually submitted.

The research packets identify each file by its SHA-256 digest. In
seventeen of the twenty sets exactly one file changed. The inventory
went from
`55956ff0adfcbe486ce58f1277b23fedfbe5de956c1fe92131e9c79e23ebbd67`
to
`9fd7342f39a8f72c222135708efb19d6a98e620980af84004bdf815625dd4100`.
The web packets bind the same file through the evidence digest. In each
case the comparison recomputed that digest with each version of the
file, then recomputed the identities of the three outputs. The former
version reproduced the archived values. The new one reproduced the
current values. The table gives the first twelve digits of each new
evidence digest. The run identifies both review packets.

| Sunday | Language | Run | Evidence | Finding on the changed source |
| --- | --- | --- | --- | --- |
| 1962 no. 22 | en-US | `1a89b7e467e30160` | `56758ebf97e9` | The commentary on the Offertory uses Augustine on Psalm CXIX §49. Thomas III.79.1 quotes the Tractates on John on unity. |
| 1962 no. 22 | es-US | `ce0723e62d49a038` | `cec061847315` | The Latin ending of Psalm 24 §22 still supplies the part missing in Spanish. The synthesis draws on Psalm 118, sermon 14 §2. |
| PC-S12-B | es-US | `30fc2257f40b0fbd` | `48a72e43a927` | Chapter 46 touches on Genesis 22. The account of Isaac and the oath comes from the Spanish City of God XVI.32. |
| 1962 no. 23 | en-US | `6297285331d7df01` | `a720dfc456f1` | Chapter 28 also cites Luke 11:20. The study draws on Ambrose VII.92–94 and Bede IV, col. 477 for the power and gifts of God. |
| 1962 no. 23 | es-US | `047d629e28c0351b` | `ec0dafa23587` | The parallel in chapter 28 leaves the two Latin witnesses to Luke 11:20 deferred. Bede on Luke 11:28 remains the homily’s source. |
| PC-S13-B | en-US | `d6100a5bd1df3d59` | `ad0ae9bc286d` | Augustine on the doves and catechumens is from Tractates X–XI on John. Thomas on Romans V.1 gives the two senses of love. |
| 1962 no. 24 | en-US | `c0a295272e3b9c00` | `e02731e3dd46` | For Galatians 4 the promise and free obedience rest on Chrysostom and Thomas, lecture 8. Augustine on the King’s hour is in the Tractates. |
| 1962 no. 24 | es-US | `e25d6bf25b38cfb4` | `26a3268adc64` | Chapter 40 discusses Isaac but leaves unresolved the source of the note on Sarah’s fear in Torres Amat, Genesis 21:9 n. 2. |
| PC-S14-B | en-US | `346f44981d8d4b52` | `8e1a65f5bba2` | Chapter 56 quotes Ephesians 2:8–10. The discussion of faith and works comes from Chrysostom IV and Thomas on Ephesians 2, lecture 3. |
| 1962 no. 25 | en-US | `fe46aaa70accbea0` | `f94a169277e1` | Note 31 quotes Challoner on Psalm 142:2 as context outside the Gradual. Discernment comes from Augustine on John XLIII.9. |
| 1962 no. 25 | es-US | `e5ff89fea7db00e0` | `5ff53733391f` | The desire to obey comes from Augustine on Psalm 118, sermon 7 §§1–3. The references to Psalm 142:2 lie outside the Gradual. |
| PC-S15-B | en-US | `4e6e8b7aed71795b` | `bcf6184d6e76` | Chapters 35–36 and 39 support study notes 5 and 41. The three previously admitted passages and their Scripture links are unchanged. |
| PC-S15-B | es-US | `ec3072df4b913207` | `befed505f6d2` | The Jeremiah 31 search found the three passages. The Spanish research set aside this English version and uses Chrysostom, Thomas and Augustine on Psalm 50 §18. |
| 1962 no. 26 | en-US | `c09f4ccd48ec78ec` | `0789222b35f2` | At Matthew 26:53 the treatise adds “thousand” to the number of legions. The study and synthesis follow Challoner. |
| 1962 no. 26 | es-US | `e2d5b1863f91430c` | `af34f954ef53` | For kingship and supplication the Spanish study uses Augustine on John LI.2–4. Innes’s notes on Hosanna belong to volume VII. |
| PC-S16-B | en-US | `b677a64a3a297e36` | `13ce44b7db56` | Chapter 40 quotes the appeal to the children of Jacob. The immediate resurrection and praise among brethren come from Expositions XXII §§20, 23. |
| PC-S16-B | es-US | `a58fac11da71afe8` | `43aef898b35f` | The same appeal closes the Spanish responsorial selection. The study and both companions draw the prompt resurrection from Augustine on Psalm 21 I §20. |

## Result

All seventeen independent readings found the cited evidence sufficient
after the addition. In the remaining three studies the inventory occurs
in neither review. These are U.S. Lent II in English and U.S. Lent III
and IV in Spanish.

Across all twenty sets, 66 of the 100 final review inputs remained
identical in full. These include all sixty study, synthesis and homily
reviews. The seventeen research and seventeen web comparisons above
account for all differences. Every study Markdown digest, content
digest and list of inputs matched. The [reader checks](readers.md)
cover the assembled editions separately.

This is the [explicit re-review](../../../guidance/liturgy/propers-three-documents.md#L766-L780)
of the inventory change for these studies. The original packets and
decisions remain as accepted, with their original evidence identities.
This review makes no determination for other studies using that file.
