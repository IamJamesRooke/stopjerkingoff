# Research

Sources, transcripts and quote checks behind the book. These are working notes from the drafting rounds (November 2026). They are evidence, not rules: the rules are in `CLAUDE.md` at the top of the repository, and where a note here disagrees with them, `CLAUDE.md` wins. Chapter names and numbers in these notes are out of date.

## What is here

- `round2/` to `round8/`, `*-dossier-*.md`, `more-sources.md`, `nofap-movement.md`: findings by topic, each quote with its source link.
- `transcripts/`: saved YouTube transcripts that quotes were checked against.
- `quote-verification.md`: the 2026-11-14 check of every quote and verse in the draft.
- `ch00-introduction.md`: sources for the Introduction.

## Adding a source

Chapter files hold book text only. When a chapter gains a quote, a fact or a figure, put its source here, in the topic file it fits or a new dated file, with the exact words, the link and the date checked. Say in the pull request which file holds it.

## Checking a Bible verse

The book quotes the World English Bible, Updated (WEBU), word for word. A full plain-text copy that cloud agents can reach is the BibleNLP eBible corpus on GitHub: `corpus/eng-engwebu.txt`, one verse per line, with the matching references in `metadata/vref.txt`. If a verse can't be checked, paraphrase it and say whose words they are.

## Rules for quotes

Never change a quote's meaning, never invent a source, and keep long quotes out of the book. Forum posters stay anonymous ("a man on a recovery forum").
