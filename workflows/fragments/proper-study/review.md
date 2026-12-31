# How to review

You did not write this work and have not seen its author's reasons. Judge it from the
files and their sources, and change nothing in it.

## First: is it true?

Most defects found in these guides are sentences that misreport their source. Take each
statement that reports one and compare it with the passage: who speaks, what he says,
about which words, and with what qualification. Four misreports are easy to miss:

- agreement claimed for several authors when one of them says it, or only part of it;
- a prayer said to ask for what it states, or to state what it asks;
- a biblical scene given details Scripture does not report;
- a translation, work or page credited wrongly.

Where an argument turns on a passage, open the source at its place and read around it; the
source pack can be wrong too. For a document, your stage gives the worksheet command. Of
each sentence the worksheet does not list, ask whose claim it is.

## Then: does it serve its reader?

Read the document from beginning to end on the converted page your stage names, as the
person it was written for. Can that reader follow each step without help, and does each
paragraph add something? The page also shows what the source hides:

- a heading that puts text under the wrong part, such as an interpretation's four senses
  inside its last subsection;
- a rubric, a cue or a mark of omission lost in an italic quotation;
- an abbreviation, shorthand code or psalm numbering never explained;
- a broken link, or a file's line numbers where a reader needs the printed place;
- TeX commands, file names or the vocabulary of production.

A program has already checked that the page holds the whole text, and that structure,
references and generated files are in order.

## What to report

- Block on a false or unsupported statement, a passage that misleads or loses its reader,
  an unmet requirement of this packet, and a fault of prose that recurs. A single lapse of
  prose is advisory. A preference between two sound sentences is not a finding.
- Write one finding for one cause and list every place. For prose, give a plain rewrite of
  at least two of them in `required_result`.
- `repair_target` owns the file that is wrong. A document that faithfully follows a wrong
  record leaves the fault with the record. When the TeX is right and only the page is
  wrong, target the document if other TeX would come out right, and otherwise use
  `escalation`.
- After a repair, compare the new sentence with its source: a rewrite can shift who said
  what, or drop a qualification.
- When you have reached your own judgement, read `notes` in the latest results of the
  author stages before you, in `build/tpt-runs/<RUN_ID>/results/`. An author who found an
  earlier file wrong says so there, and only a reviewer can send it back.
