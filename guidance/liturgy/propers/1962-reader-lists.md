# How reader lists present the 1962 Sundays

Whoever edits the [Traditional Latin Mass catalog](../../../library/traditional-latin-mass.md),
the web Propers browser and search, or the terminal reader's Propers list needs
this file; the author of a guide does not. It owns the order, marks and notes of
those lists for every missal that holds these formularies: the 1962 Missal and
its pre-1955 recension.

It governs presentation only. Identities, numbers, keys, labels and seasons
belong to the [registry](../roman-1962-propers.md#canonical-temporal-registry),
the calendar source keeps liturgical-year order, and the
[production plan](../propers-production-plan.md) keeps numeric order.

## The resumed Sundays

The resumed Sundays after the Epiphany (`64`–`67`) form their own section,
"Resumed Sundays", after the Twenty-fourth and Last Sunday after Pentecost
(`68`). Each is a full entry, in numeric order, because each is a distinct
formulary and not a sub-line of the Sunday it resumes. The after-Pentecost run
therefore ends at `68`, and no list names a Sunday after Pentecost beyond the
Twenty-fourth.

Two marked notes go with the lists:

- The Sundays after the Epiphany (`13`–`17`) and `68` carry the first. It says
  that they move with the date of Easter.
- The resumed Sundays carry the second. It says when a resumed Sunday is said and
  how it differs from the Sunday it resumes: it keeps that Sunday's orations,
  Epistle and Gospel, sings the five chants of the Twenty-third Sunday after
  Pentecost, and belongs to the season after Pentecost.

The notes say no more than that. [Calendar
computation](../calendar-computation.md#1962-sunday-computation) owns the
arithmetic, and each resumed Mass's own record owns its texts.

`tools/mass-propers` (`RESUMED_SUNDAYS`, `RESUMED_LIST_SEASON`, `RESUMED_NOTE`,
`EASTER_DEPENDENCE_NOTE`) is the one owner of the order, the display season and
the notes. Browser and terminal lists receive them in the generated `listing`
data and do not re-sort them; each list numbers its marks (†, then ‡) in its own
order. The producer refuses to describe a resumed Mass whose record no longer
takes its counterpart's texts and the Twenty-third Sunday's chants. The catalog
gives the resumed Sundays their own table under its Proper of Time table and
repeats both notes word for word;
`tools/tests/test_calendar_computation_guidance.py` holds it to the producer.

## The Advent handbook cue

Immediately above the catalog's Proper of Time table stands the italic cue
`*Advent handbook*`, with a marked link to each available edition. The
handbook's own row stays in
[Seasonal Handbooks](../roman-1962-seasonal-handbooks.md#collection-identity),
and its Sunday Masses stay in the Proper of Time table. Only the catalog carries
the cue.

## The Four Last Things

A short block follows the Proper of Time table, before its notes: the series'
name, linked to its Faith catalog entry and marked §, then one line for each
provider linking Death, Judgment, Hell and Heaven by subject. The § note follows
the † note. Only the catalog carries the block. The essays are not pinned to
rows, because which formularies fall on the last four Sundays changes with the
date of Easter. Linking another catalog's work is an exception that
[repository](../../repository.md#public-navigation-and-catalog) records.

The note says what the evidence supports. The liturgy itself turns to the last
things as the year ends and begins: All Souls; the Last Sunday's Gospel, Matthew
24:15–35; the First Sunday of Advent's, Luke 21:25–33. An old custom gave the
four Sundays of Advent to them in preaching (F. R. H. H. Noyes, *Advent
Addresses, or Meditations on the Four Last Things*, London 1871; the Church of
England's *The Promise of His Glory*, 1991, calls them the traditional summary
of Advent's themes). The note does not say that the Church has long preached them
on the Sundays before Advent; the search found that only as recent parish
practice and as the 1991 book's proposal. Do not add the claim without new
evidence.
