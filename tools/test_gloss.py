#!/usr/bin/env python3
"""Behavioural tests for tools/gloss.py — run: python3 tools/test_gloss.py"""
import subprocess, sys, tempfile
from pathlib import Path

TOOL = Path(__file__).with_name("gloss.py")
PASS = FAIL = 0


def run(cmd, path):
    r = subprocess.run([sys.executable, str(TOOL), cmd, str(path)],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def case(name, ok, detail=""):
    global PASS, FAIL
    if ok:
        PASS += 1; print(f"  PASS  {name}")
    else:
        FAIL += 1; print(f"  FAIL  {name}  {detail}")


TABLE = """<!-- gloss-table:start -->
| 英文術語 | 中文 | 信心分 | 來源 | 定義 |
|---|---|---|---|---|
| data breach | 資料外洩 | L5 | PCPD | 個人資料外洩事故 |
| blast radius | 影響範圍 | L3 | 自撰 | 受影響系統範圍 |
<!-- gloss-table:end -->
"""

BODY = """# Playbook 99 — Test

> **機構名稱 (Entity)：** 測試機構（Test Org）

The data breach was contained. Later we discuss the same data breach again
and the blast radius of the incident.

```
data breach inside a fence must not be glossed
```
"""


def make(dirpath, table=TABLE, body=BODY):
    p = Path(dirpath) / "pb.md"
    p.write_text(body + "\n" + table)
    return p


print("gloss.py behaviour")

with tempfile.TemporaryDirectory() as d:
    p = make(d)
    orig = p.read_text()
    rc, out = run("apply", p)
    t1 = p.read_text()
    case("apply inserts glosses", "inserted 2 gloss" in out, out)
    case("first occurrence glossed", "data breach（資料外洩）" in t1)
    case("second occurrence not glossed", t1.count("（資料外洩）") == 1)
    case("term inside code fence untouched", "data breach inside a fence" in t1)

    rc2, out2 = run("apply", p)
    case("idempotent (second run no change)", p.read_text() == t1, out2)
    case("idempotent reports up to date", "up to date" in out2, out2)

    # additive: removing glosses restores original
    restored = t1.replace("（資料外洩）", "").replace("（影響範圍）", "")
    case("diff is purely additive", restored == orig)

    rc3, out3 = run("check", p)
    case("check passes on clean file", rc3 == 0, out3)

with tempfile.TemporaryDirectory() as d:
    p = make(d, body=BODY.replace("blast radius of the incident", "blast radius（錯誤譯法） of the incident"))
    rc, out = run("check", p)
    case("mismatch detected", rc == 1 and "inline gloss" in out, out)

with tempfile.TemporaryDirectory() as d:
    # keep the row in the table, remove the term from the prose -> orphan
    p = make(d, body=BODY.replace("and the blast radius of the incident", "."))
    rc, out = run("check", p)
    case("orphan term detected", rc == 1 and "orphan" in out, out)

with tempfile.TemporaryDirectory() as d:
    p = make(d, table=TABLE.replace("| L3 | 自撰 |", "| L2 | 推導 |"))
    rc, out = run("check", p)
    case("L2 rejected", rc == 1 and "never ship" in out, out)

with tempfile.TemporaryDirectory() as d:
    p = make(d, table=TABLE.replace("| data breach | 資料外洩 | L5 | PCPD |", "| data breach | 資料外洩 | L5 |  |"))
    rc, out = run("check", p)
    case("L5 without 來源 rejected", rc == 1 and "requires 來源" in out, out)

with tempfile.TemporaryDirectory() as d:
    p = make(d, table=TABLE.replace("| blast radius | 影響範圍 | L3 | 自撰 |", "| blast radius | 影響範圍 | L3 |  |"))
    rc, out = run("check", p)
    case("L3 without note warns", "warn" in out, out)

with tempfile.TemporaryDirectory() as d:
    # term present only in a heading -> not an orphan under the relaxed rule
    body = BODY.replace("and the blast radius of the incident.", "## Blast Radius Considerations")
    p = make(d, body=body)
    rc, out = run("check", p)
    case("heading-only term is not orphan", "orphan" not in out, out)

with tempfile.TemporaryDirectory() as d:
    body = BODY.replace("and the blast radius of the incident.", "Totally unrelated text.")
    p = make(d, body=body)
    rc, out = run("check", p)
    case("truly absent term is orphan", rc == 1 and "orphan" in out, out)

with tempfile.TemporaryDirectory() as d:
    t = TABLE.replace("| blast radius | 影響範圍 | L3 | 自撰 | 受影響系統範圍 |",
                      "| identity document number | 身份證明文件號碼 | L5 | 政府表格用語 | 文件上的編號 |")
    body = BODY.replace("and the blast radius of the incident", "covering identity document numbers held")
    p = make(d, table=t, body=body)
    rc, out = run("check", p)
    case("plural form matches (number -> numbers)", "orphan" not in out, out)

with tempfile.TemporaryDirectory() as d:
    t = TABLE.replace("| blast radius | 影響範圍 | L3 | 自撰 | 受影響系統範圍 |",
                      "| business email compromise (BEC) | 商業電郵騙案 | L4 | 警方用語 | 商業電郵騙案 |")
    body = BODY.replace("and the blast radius of the incident", "direct BEC/CEO-fraud against firms")
    p = make(d, table=t, body=body)
    rc, out = run("check", p)
    case("abbreviation form matches (BEC alone)", "orphan" not in out, out)

with tempfile.TemporaryDirectory() as d:
    # two terms on ONE line: later insertion sits left of the first one -> offsets shift
    t = ("<!-- gloss-table:start -->\n| 英文術語 | 中文 | 信心分 | 來源 | 定義 |\n|---|---|---|---|---|\n"
         "| data user | 資料使用者 | L5 | 條例 | 控制資料的人 |\n"
         "| data subject | 資料當事人 | L5 | 條例 | 資料所關乎的人 |\n"
         "<!-- gloss-table:end -->\n")
    body = "# Playbook 99\n\nThe data user owes duties to data subjects whose records leaked.\n"
    p = make(d, table=t, body=body)
    rc, out = run("apply", p)
    case("two insertions on one line stay additive", rc == 0 and "inserted 2" in out, out)

with tempfile.TemporaryDirectory() as d:
    t = TABLE.replace("<!-- gloss-table:end -->",
                      "| HKID | 香港身份證 | L5 | 官方用語 | 身份證明文件 |\n<!-- gloss-table:end -->")
    body = BODY.replace("and the blast radius of the incident.",
                        "and the blast radius of the incident, plus HKID-misuse guidance for holders.")
    p = make(d, table=t, body=body)
    rc, out = run("check", p)
    case("hyphenated compound counts as present", "orphan" not in out, out)

with tempfile.TemporaryDirectory() as d:
    body = BODY.replace("The data breach was contained.",
                        "The Macau Personal Data Protection Act applied. The personal data of patients was involved. The data breach was contained.")
    t = TABLE.replace("| data breach | 資料外洩 | L5 | PCPD | 個人資料外洩事故 |",
                      "| personal data | 個人資料 | L5 | PDPO | 可辨識身分的資料 |\n"
                      "| data breach | 資料外洩 | L5 | PCPD | 個人資料外洩事故 |")
    p = make(d, table=t, body=body)
    rc, out = run("apply", p)
    txt = p.read_text()
    case("proper noun not glossed", "Personal Data（" not in txt, out)
    case("standalone term still glossed", "personal data（個人資料）" in txt.lower(), out)

print(f"\n{PASS} passed, {FAIL} failed")
sys.exit(1 if FAIL else 0)
