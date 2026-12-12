# HK Breach Tabletop — Sector Synthesis

> **The board-level artefact.** Ten tabletop drills on real Hong Kong breaches (30 Nov – 9 Dec 2026) distilled into cross-cutting patterns. Each claim is receipted in the playbooks or the intel file.
> **Authored:** 9 Dec 2026 · **Status:** Living document — updated as new drills land.

---

## 0. Why this document exists — and how far to trust each line

Each playbook (01–10) is a single incident. This is the **meta-layer**: the patterns that repeat across all ten, the lessons a CISSP can hand to a board, and the OSINT-hygiene discipline that made the corpus defensible.

### 0.1 Provenance — two tiers, deliberately separated

**Tier 1 — drill-verified.** Facts checked against primary sources during the verify-then-commit pass: organisation statements, government press releases (DH, Health Bureau, WSD), the eHRO suspension table, HKICPA's own notice, e-legislation. These underpin Drills 01–10 and every pattern below.

**Tier 2 — board-level only.** Rows in the intel file drawn from the PTS tracker and media reporting, **not** verified against a primary source by this project. These include: 24/7 Fitness, Bupa, OneDegree, Gleneagles, HKMU, EGL Tours, SOGO / Chow Sang Sang, URBTIX, SmartPLAY, Prudential / FWD, Luk Fook. **Treat these as leads, not evidence.** Do not cite them externally without a primary-source check.

**Why this section exists:** a document that mixes verified and unverified claims under one disclaimer teaches readers to trust all of it. The tiering is the point.

Ten drills, one consistent gate: **author → verify → demote-or-confirm → commit.** Across ten passes, roughly **twenty claims were demoted or corrected** (§10).

---

## 1. The ten drills at a glance

| # | Incident | The unique lesson it contributes |
|---|---|---|
| 01 | Octopus | **Payee records ≠ customers.** A payment-rail breach reaches people who never held your product. |
| 02 | Construction Industry Council | **A statutory register behind one app is a single point of failure** — ~500k workers, one surface. |
| 03 | Quality HealthCare | **Sector-wide containment by the regulator.** The victim's own IR is standard; the eHealth suspension is not. |
| 04 | Water Supplies Dept | **Supply-of-trust.** The attacker abused the system's own email — SPF/DKIM/DMARC cannot stop a real account. |
| 05 | HK Shue Yan University | **Dual-incident IR.** Two systems, one day — is your incident model built for one incident? |
| 06 | Manulife HK | **Trusted third-party surface.** Doctors, not customers, were the users — the portal-hardening reflex aims wrong. |
| 07 | HKICPA | **Professional register + confirmed exfiltration.** Identity-document numbers on a high-income, publicly identifiable population. |
| 08 | Sun Life HK | **Known-category health data.** Tiered notification: ~800 people need different words than ~110,000. |
| 09 | HK Adventist Hospital | **Travel identity + prolonged suspension.** Passport numbers, and the only still-open eHealth plug at time of writing. |
| 10 | Social Career | **Custodian duty.** Holding data for 1,900 organisations — who notifies whom, who owns the apology? |

Read as a set, they span payment rails, statutory registers, health infrastructure, government services, education, insurance, and civil society.

---

## 2. Pattern 1 — eHealth: demonstrable containment, not breach size

Live suspension status (eHRO table, as at 9 Dec 2026):

| Provider | Suspended | Resumed |
|---|---|---|
| Gleneagles Hospital Hong Kong | 23 Nov | 30 Nov (7 days) |
| Quality HealthCare Medical Services | 30 Nov | 3 Dec (3 days) |
| **HK Adventist Hospital – Stubbs Road** | 1 Dec | **Until further notice** |
| **The Prince Philip Dental Hospital** | 8 Dec | **Until further notice** |
| **Senior Citizen Home Safety Association** | 9 Dec | **Until further notice** |
| Hong Kong Baptist Hospital | 4 Dec | No suspension required after assessment |

**The thesis:** restoration does not track breach size or data sensitivity. It tracks **demonstrable containment**. The two providers restored quickly produced independent assessments and isolation evidence; the three still suspended have not, publicly, met that bar.

**Board implication:** a regulator-imposed outage is now a predictable consequence of a healthcare-sector breach. Pre-build the **reconnection-evidence package** — independent assessment, data-flow isolation proof, remediation verification — so a suspension is measured in days.

---

## 3. Pattern 2 — identity minimisation is the highest-leverage control

The recurring red flag is the **non-revocable identifier**. Tier-1 (drill-verified) scale:

- Construction Industry Council — ~500,000 workers (HKID)
- Quality HealthCare — ~300,000 (HKID)
- HKICPA — ~110,000 (identity-document numbers; full/partial not specified)
- Octopus — ~700 identity-document copies
- HK Adventist Hospital — 1,244 (HKID **+ passport**)
- HK Shue Yan University — 227 (partial ID numbers)

The same question recurs in every playbook: **does the system need the full identifier after verification, or can it be tokenized or purged?** And the same retention tension recurs under DPP2: former members, former workers and former patients still sitting in live systems.

**Board implication:** identity-document minimisation can move a CRITICAL breach to HIGH and a HIGH to a nuisance. A leaked HKID is permanent — permanence is what makes incidents expensive.

---

## 4. Pattern 3 — supplier and third-party risk is the recurring door

- **EGL Tours** is described in the intel file as a third-party supplier breach — **Tier 2, not drill-verified.** Treat as a lead.
- **Drill-verified supplier *surfaces*:** Manulife (vendor-built doctor-facing app), HKICPA (member-portal vendor), Sun Life (health-claims processor), CIC (app vendor), Octopus (FPS integration partner), Social Career (hosting provider). In each, no supplier was publicly named — the risk is structural, not confirmed.

**The pattern:** non-core, vendor-built systems often sit **outside core security monitoring and receive less IAM rigour** — which is where incidents cluster. "Not part of core infrastructure" is simultaneously a blast-radius *limit* and a monitoring *blind spot*.

**Board implication:** extend supplier assurance to **every internet-facing system**, not just core. Contractual security clauses, audit rights and pentest reports — for the vendor-built doctor form as much as for the crown jewels.

---

## 5. Pattern 4 — disclosure timing: the spread is defensible only if pre-committed

Awareness → disclosure gaps (Tier-1 verified):

| Incident | Gap | Posture at disclosure |
|---|---|---|
| HKICPA | 1 day | Confirmed exfiltration ("accessed and obtained") |
| Water Supplies Dept | 2 days | Access + weaponised email channel |
| Sun Life | ~2–3 days | Known-category health data |
| Manulife | 3 days | Open scope (data types still being assessed) |
| Octopus | 5-day scope expansion | 27 Nov initial → 2 Dec wider finding |
| HK Adventist Hospital | 13 days | 18 Nov detection → 1 Dec disclosure, exposure risk |

**The pattern:** fast disclosure correlates with *confirmed exfiltration*; slow disclosure correlates with *open scope under assessment*. Both can be defensible — but the gap needs an answer **before the regulator asks**. The mandatory-notification proposal (announced 30 Nov 2026) will convert these into hard deadlines.

**Board implication:** pre-commit disclosure triggers. "We disclose when X is confirmed" is a policy; improvising at T+24h is a liability.

---

## 6. Pattern 5 — the verb taxonomy: accessed / exposed / exfiltrated

The most important word in any breach statement, and where precision most often dies:

| Incident | The verb used | Classification |
|---|---|---|
| HKICPA | "accessed **and obtained**" | **Exfiltration** |
| Water Supplies Dept | email account "illegally used" | Integrity compromise |
| Sun Life | "may have been unlawfully accessed" | Access |
| Social Career | "**queried** without authorisation" (未經授權查詢) | Access |
| HK Adventist Hospital | "no evidence **downloaded, used or published**" | Exposure risk |
| Manulife | "unauthorised access… types still being assessed" | Open scope |

**The rule:** severity must track the **verb**, not the headcount. A 1.3M-record contact-list exposure is a phishing problem; a 1,244-record HKID+passport exposure is an identity problem. Round numbers inflate; verbs decide.

**Board implication:** demand the verb. Never accept a severity rating without knowing whether data was accessed, exposed or taken.

---

## 7. Pattern 6 — the custodian / trusted-third-party duty problem

Three drills share a structural question:

- **Social Career:** holds volunteer data *on behalf of* 1,900 NGOs. Who is the data user? Who notifies whom? Who owns the apology?
- **Manulife:** doctors are the application's users, acting as data-entry proxies for customers. Are the doctors themselves affected individuals?
- **Octopus:** FPS payee records include people who never held an Octopus Wallet. The affected population exceeds the customer base.

**The recurring question:** when data flows through an intermediary, the legal duty and the *relationship* duty split. The platform holds the data; the partner organisation holds the trust.

**Board implication:** if you hold data for others (or they for you), negotiate the notification playbook — who notifies whom, in what sequence, with what words — in contracts *before* the incident.

---

## 8. Pattern 7 — IR models are built for one incident

HK Shue Yan University is the cleanest demonstration: two systems, one day, one team. Duplicated triage, contested forensic resources, and an ordering decision nobody had pre-made.

**Board implication:** drill **N-concurrent incidents**, not just single breaches. Pre-define the ordering doctrine — integrity-first (live access) versus confidentiality-first (exfiltrated data) — because deciding it under dual-incident pressure is how mistakes compound.

---

## 9. Pattern 8 — regulator posture tracks scope and sensitivity, not size

PCPD instruments varied:

| Incident | PCPD instrument | Confidence |
|---|---|---|
| Sun Life | Full investigation (展開調查) | ✅ Tier 1 |
| Manulife | Compliance review (循規審查) | ✅ Tier 1 |
| Hong Kong Baptist Hospital | — | ⚠️ Not verified |

Two insurers, same surge window, different instruments. **Board implication:** regulator posture signals perceived severity and scope. With the mandatory-notification and fines proposal pending, the voluntary era is ending — prepare for mandatory timelines now.

---

## 10. The OSINT-hygiene lesson — the demotion taxonomy

Across ten verify-then-commit passes, the errors followed a consistent taxonomy:

| Error class | Example from this project | Consequence if uncaught |
|---|---|---|
| **Round numbers** | "82,000" — actually derived by subtraction | A figure that never existed hardens into fact |
| **Implied severity** | "full HKIDs" — the notice never said "full" | A CRITICAL rating the source won't carry |
| **Unattributed counts** | "five applications suspended" — absent from the release | Inflated operational impact |
| **Overstating verbs** | accessed → obtained → queried | Exfiltration claimed where only access existed |
| **Missing qualifiers** | "no evidence of download/use/publication" omitted | Exposure risk misread as confirmed loss |
| **Cross-border dimension** | Macau regulatory trigger missed entirely | Half the regulatory exposure invisible |
| **Placeholder drift** | `/Users/username/...` on a Linux host | An agent "discovered" a problem that was its own placeholder |


### 10.1 Rule Zero — verify the *direction*, not just the discrepancy

When two files disagree, finding the disagreement is only half the work. **Before prescribing which side changes, verify the direction against a primary source.** Consistency is not correctness: two files can agree and both be wrong, and two files can disagree where the supposedly incorrect one is the verified brand name.

**Worked example — the audit that drifted (10 Dec 2026).** A bilingual-glossary audit of this repo raised seven findings. Five were sound. Two prescribed a correction in the wrong direction:

| Finding | Audit prescribed | Primary source said | Outcome |
|---|---|---|---|
| F1 — `一線通管家易` vs `管家易` | Change glossary → `管家易` | SCHSA's own site carries **一線通管家易®**; `管家易` is its *own* short form | Reversed — glossary kept the registered brand |
| F6 — `香港港安醫院—司徒拔道` vs `（司徒拔道）` | Change playbook → parens | DH's Chinese release uses the **dash** | Reversed — glossary moved to the dash |

Both prescriptions were internally consistent with the repo and would have passed a consistency check — and both would have replaced a verified form with an unverified one.

**The meta-error, named:** the audit treated the **intel file as ground truth** and the glossary as the deviation. But the intel file is **Tier 2** (tracker- and media-derived, per §0.1), while the glossary's job is to hold the **registered** form. The tier discipline that governs fact claims governs nomenclature too — and it did not survive contact with a consistency check until a primary source was consulted.

**Rule Zero, stated plainly:**

> Before prescribing *which side* of a discrepancy changes, verify the direction against a primary source. Two files agreeing does not make them right; two files disagreeing does not make the minority wrong.

This applies to the verifier as much as the author. In this project, the verify-gate has now caught precision drift at three levels: in drafts (§10 table), in structural edits (the orphaned `<tr>`), and in an **audit** (§10.1). The gate is not a stage of the pipeline; it is a property of every claim.

**The lesson is not that drafts are unreliable. It is that precision drift is predictable** — and a two-operator pipeline (author + verifier) with an assert-before-write gate catches it. The same discipline applies in a board room: **verify the verb, the qualifier and the attribution before the number.**

---

## 11. What I would tell a board — eight recommendations

1. **Minimise identity-document storage** — tokenize or purge after verification; highest-ROI control in this corpus. *(Pattern 2)*
2. **Pre-build the reconnection-evidence package** — if you touch a shared sector system, prove containment fast or expect a suspension. *(Pattern 1)*
3. **Extend supplier assurance to every internet-facing system** — non-core vendor apps are the recurring door. *(Pattern 3)*
4. **Pre-commit disclosure triggers** — the aware→disclose gap must be policy, not improvisation. *(Patterns 4, 9)*
5. **Demand the verb** — never accept a severity rating without access/exposure/exfiltration stated. *(Pattern 5)*
6. **Negotiate custodian duties in contracts** — define who notifies and who apologises. *(Pattern 6)*
7. **Drill N-concurrent incidents** — and pre-define the ordering doctrine. *(Pattern 7)*
8. **Run a two-operator verify gate on breach intelligence** — it corrected roughly twenty precision-drift errors in this corpus alone. *(Pattern 10)*

---

## Sources

Tier-1 claims are receipted in `playbooks/01`–`10`; Tier-2 rows are in `data/incidents-2026-12-week.md`. Primary sources used: organisation statements (Octopus, HKICPA, Sun Life, Manulife, Adventist, CIC, QHMS, Social Career, WSD), government releases (DH, Health Bureau, WSD, HKICPA newsroom), the eHealth eHRO suspension table, PCPD notices, RTHK, Ming Pao, Sing Tao, The Standard, HK01, TVB, SCMP, HKCERT, and e-legislation (Cap. 50, Cap. 486, Cap. 587, Cap. 588, Cap. 625).

*Training artefact compiled from public reporting. Not legal, regulatory or security advice. Not affiliated with any named organisation.*
