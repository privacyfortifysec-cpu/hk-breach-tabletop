# tools/ — gloss gate

Developer documentation. Not reader-facing; no content of the war-room corpus lives here.

## Usage

```
python3 tools/gloss.py apply  <file.md>   # insert first-prose-occurrence glosses (idempotent)
python3 tools/gloss.py check  <file.md>   # mismatch / orphan / level-rule gate
python3 tools/gloss.py verify <file.md>   # confidence columns only
python3 tools/test_gloss.py               # behavioural tests
```

Tables are found by their five-column header (`英文術語 | 中文 | 信心分 | 來源 | 定義`),
so a file may contain any number of them — the master glossary has six.

## Gates

- **Additive-only** — after inserting, removing the insertions must restore the source
  byte-for-byte. Insertions are undone in reverse application order (see below).
- **Idempotent** — a second `apply` changes nothing.
- **Mismatch** — an inline gloss differing from its table row fails; a parenthetical
  belonging to a *different* table row is tolerated (nested terms such as
  `access` inside `unauthorised access`).
- **Orphan** — a table term appearing nowhere in the file fails. Matching accepts prose,
  headings and table cells, plural suffixes, space/hyphen variants, simple stems
  (`eradicat` ~ `Eradicate`) and parenthetical abbreviations (`(BEC)` ~ `BEC`).
  Gloss tables themselves are excluded, so the rule cannot be satisfied trivially.
- **Levels** — `L5`/`L4` require 來源; `L2`/`L1` never ship; `L3` without a note warns.

## Deferred (batch after drills 03–10)

1. **Bold gloss placement** — when a term is wrapped in `**…**`, the gloss lands inside
   the emphasis (`**personal data（個人資料）**`) rather than after it. Cosmetic.
2. **Form-matching limits** — handled: plurals, hyphen/space, stems, `(ABC)` abbreviations.
   Not handled: irregular plurals, inflected verbs that the suffix list misses.
   **Observed:** `diagnosis` → `diagnoses` defeated the matcher in the Drill 06 pre-check
   (2026-12-12). Fold into the next tooling pass; workaround is to drop the term or edit the text.

## Change log

- v5 — plural boundaries, abbreviation variants, longest-term-first application.
- v6 — fixed offset drift when two glosses land on one line: `strip_insertions` now undoes
  insertions in reverse application order instead of by column.
