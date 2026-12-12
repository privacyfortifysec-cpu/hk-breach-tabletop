#!/usr/bin/env python3
"""gloss.py — inline gloss generator + consistency gate.

Subcommands
  check   validate table + inline glosses (mismatch, orphan, level rules). Exit 1 on error.
  apply   insert missing first-occurrence inline glosses. Idempotent.
  verify  validate the confidence columns only (L5/L4 need 來源; L2/L1 forbidden).

Table lives between <!-- gloss-table:start --> and <!-- gloss-table:end -->,
five columns:  英文術語 | 中文 | 信心分 | 來源 | 定義
"""
import re
import sys
from pathlib import Path

START = "<!-- gloss-table:start -->"
END = "<!-- gloss-table:end -->"
LEVELS = ("L5", "L4", "L3", "L2", "L1")
COLUMNS = ("英文術語", "中文", "信心分", "來源", "定義")


def parse_tables(text):
    """Return (rows, found). Scans EVERY five-column table in the file, so the
    master glossary (six section tables) verifies the same way a playbook does."""
    rows, found = [], False
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        st = lines[i].strip()
        if st.startswith("|"):
            cells = [c.strip() for c in st.strip("|").split("|")]
            if len(cells) >= 5 and cells[0] in ("英文", "英文術語") and "信心分" in cells:
                found = True
                i += 1
                while i < len(lines) and lines[i].strip().startswith("|"):
                    v = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                    if not (set("".join(v)) <= set("-: ")) and len(v) >= 5:
                        rows.append(dict(term=v[0], zh=v[1], level=v[2], source=v[3], defn=v[4]))
                    i += 1
                continue
        i += 1
    return rows, found


def line_flags(lines):
    """Yield (line, glossable) — prose only: no headings, tables, fences, entity lines."""
    fence = in_table = False
    for ln in lines:
        s = ln.strip()
        if s.startswith("```"):
            fence = not fence
            yield ln, False; continue
        if fence:
            yield ln, False; continue
        if START in s:
            in_table = True; yield ln, False; continue
        if END in s:
            in_table = False; yield ln, False; continue
        if in_table:
            yield ln, False; continue
        if s.startswith("#") or s.startswith("|") or "機構名稱" in s:
            yield ln, False; continue
        yield ln, True


def term_regex(term):
    return re.compile(r"(?<![\w-])" + re.escape(term) + r"(?![\w-])", re.I)


def find_gloss(line, match):
    """If the match is already followed by （...）, return that parenthetical text."""
    tail = line[match.end():]
    if not tail.startswith("（"):
        return None
    close = tail.find("）")
    return tail[1:close] if close > 0 else None



def next_word_capitalised(line, match):
    """True when the match is followed by a capitalised word — i.e. it is part of a
    longer proper noun (Macau Personal Data Protection Act), not a standalone term."""
    rest = line[match.end():].lstrip()
    rest = rest.lstrip("*_([\u2018\u201c")
    return bool(rest) and rest[0].isupper()



def candidate_matches(line, term):
    """All variant matches on a line, ordered by start position."""
    out = []
    for v in variants(term):
        for m in flex_regex(v).finditer(line):
            out.append((m, v))
    out.sort(key=lambda x: (x[0].start(), -len(x[1])))
    return out


def apply_glosses(text, rows):
    """Insert first-occurrence glosses. Returns (new_text, insertions) where
    insertions are (line_idx, col, length) of added text."""
    lines = text.split("\n")
    flags = list(line_flags(lines))
    insertions = []
    for row in sorted(rows, key=lambda r: -len(r["term"])):
        term, zh = row["term"], row["zh"]
        rx_guard = term
        if "(" in rx_guard and not ABBR_RE.match(rx_guard):
            continue  # carries a non-abbreviation parenthetical; skip inline glossing
        for idx, (line, ok) in enumerate(flags):
            if not ok:
                continue
            done = False
            for m, _v in candidate_matches(line, term):
                if find_gloss(line, m) is not None:
                    done = True          # first occurrence already glossed
                    break
                if next_word_capitalised(line, m):
                    continue             # proper noun; try the next match on this line
                ins = "（" + zh + "）"
                newline = line[:m.end()] + ins + line[m.end():]
                lines[idx] = newline
                flags[idx] = (newline, ok)
                insertions.append((idx, m.end(), len(ins)))
                done = True
                break
            if done:
                break
    return "\n".join(lines), insertions


def strip_insertions(text, insertions):
    """Undo insertions in exact reverse application order. Sorting by column is
    wrong: a later insertion earlier on the same line shifts the offsets recorded
    for earlier ones, so removal must mirror insertion sequence, not position."""
    lines = text.split("\n")
    for idx, col, length in reversed(insertions):
        ln = lines[idx]
        lines[idx] = ln[:col] + ln[col + length:]
    return "\n".join(lines)



SUFFIXES = ("ation", "tion", "ing", "ed", "ment", "al")


def flex_regex(text, prefix=False):
    """Space/hyphen interchange; optional plural suffix for whole terms.
    prefix=True drops trailing boundary so stems match (eradicat ~ Eradicate)."""
    body = r"[\s\-]".join(re.escape(tok) for tok in re.split(r"[\s\-]", text))
    tail = "" if prefix else r"(?:e?s)?(?![\w-])"
    return re.compile(r"(?<![\w-])" + body + tail, re.I)


ABBR_RE = re.compile(r"^(.*?)\s*\(([A-Z][A-Z0-9/]{1,12})\)$")


def variants(term):
    """Full term, plus base and bare abbreviation for 'thing (ABC)' entries."""
    out = [term]
    m = ABBR_RE.match(term)
    if m:
        for v in (m.group(1).strip(), m.group(2)):
            if v and v not in out:
                out.append(v)
    return out


def earliest_match(line, term):
    """Earliest match of any variant, preferring the longest variant at equal start."""
    best = None
    for v in variants(term):
        m = flex_regex(v).search(line)
        if m and (best is None or (m.start(), -len(v)) < (best[0].start(), -len(best[1]))):
            best = (m, v)
    return best


def content_without_gloss_tables(text):
    """Playbook content minus the 5-column gloss tables, for orphan detection."""
    out, in_gloss = [], False
    for ln in text.split("\n"):
        st = ln.strip()
        if st.startswith("|"):
            cells = [c.strip() for c in st.strip("|").split("|")]
            if len(cells) >= 5 and cells[0] in ("英文", "英文術語") and "信心分" in cells:
                in_gloss = True
                continue
        elif in_gloss:
            in_gloss = False
        if not in_gloss:
            out.append(ln)
    return "\n".join(out)


def appears_anywhere(term, content):
    """Relaxed presence test: prose, heading or table cell (gloss tables excluded).
    Slash-parts, plurals, space/hyphen variants, stems and parenthetical abbreviations count."""
    for part in [x.strip() for x in term.split("/") if x.strip()]:
        for v in variants(part):
            if flex_regex(v).search(content):
                return True
            # hyphenated compounds: HKID-misuse, blast-radius. Presence only —
            # inline glossing still uses the strict boundary so we never insert
            # inside a compound word.
            body = r"[\s\-]".join(re.escape(tok) for tok in re.split(r"[\s\-]", v))
            if re.search(r"(?<![\w-])" + body + r"(?=-[\w])", content, re.I):
                return True
        for suf in SUFFIXES:
            stem = part[:-len(suf)]
            if part.lower().endswith(suf) and len(stem) >= 5:
                if flex_regex(stem, prefix=True).search(content):
                    return True
    return False


def check_text(text, rows, has_table, orphan_check=True):
    errors, warnings = [], []
    if not has_table:
        return ["no gloss table found (markers missing)"], warnings
    for row in rows:
        tag = row["term"]
        if row["level"] not in LEVELS:
            errors.append(f"{tag}: bad level {row['level']!r}")
        if row["level"] in ("L5", "L4") and not row["source"]:
            errors.append(f"{tag}: {row['level']} requires 來源")
        if row["level"] in ("L2", "L1"):
            errors.append(f"{tag}: {row['level']} must never ship")
        if row["level"] == "L3" and not row["source"]:
            warnings.append(f"{tag}: L3 with no note in 來源")
    valid_zh = {r["zh"] for r in rows}
    content = content_without_gloss_tables(text)
    flags = list(line_flags(text.split("\n")))
    for row in rows:
        term, zh = row["term"], row["zh"]
        for v in variants(term):
            for line, ok in flags:
                if not ok:
                    continue
                for m in flex_regex(v).finditer(line):
                    got = find_gloss(line, m)
                    if got is not None and got != zh and got not in valid_zh:
                        errors.append(f"{term}: inline gloss （{got}） != table （{zh}）")
        if orphan_check and not appears_anywhere(term, content):
            errors.append(f"{term}: orphan term — appears nowhere in the playbook (prose, heading or table)")
    return errors, warnings


def main(argv):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("check", "apply", "verify"))
    ap.add_argument("paths", nargs="+")
    a = ap.parse_args(argv)

    rc = 0
    for raw in a.paths:
        p = Path(raw)
        text = p.read_text()
        rows, has_table = parse_tables(text)

        if a.cmd == "verify":
            errs, warns = check_text(text, rows, has_table, orphan_check=False)
            errs = [e for e in errs if "inline gloss" not in e]
        elif a.cmd == "check":
            errs, warns = check_text(text, rows, has_table)
        else:  # apply
            if not has_table:
                print(f"{p}: no gloss table, skipped"); continue
            new, ins = apply_glosses(text, rows)
            if new != text:
                # additive guarantee: removing our insertions must restore the original byte-for-byte
                assert strip_insertions(new, ins) == text, f"{p}: non-additive change detected"
                p.write_text(new)
                print(f"{p}: inserted {len(ins)} gloss(es)")
            else:
                print(f"{p}: up to date ({len(rows)} terms)")
            errs, warns = check_text(p.read_text(), rows, has_table)

        for w in warns:
            print(f"  warn  {p.name}: {w}")
        for e in errs:
            print(f"  ERROR {p.name}: {e}")
            rc = 1
        if not errs and not warns:
            print(f"{p}: clean")
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
