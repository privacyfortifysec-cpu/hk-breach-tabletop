# Playbook 10 — Social Career · Volunteer Platform Server Intrusion

> **機構名稱 (Entity)：** 社職（Social Career）

> **Type:** Tabletop exercise (post-incident war-gaming, live-triage drill)
> **Incident:** Social Career (社職) — abnormal network activity on servers, detected 30 Nov 2026, disclosed 1 Dec 2026
> **Scale:** affected headcount **unpublished**; platform serves 160,000+ volunteers and 1,900+ partner organisations
> **Classification:** MEDIUM-HIGH (third-party-custodian data; scope still open)
> **Authored:** 9 Dec 2026
> **Status:** Exercise material only — not an official account of the incident

---

## 0. Executive summary

Social Career (社職) — a Hong Kong volunteer-matching platform connecting **160,000+ volunteers** with **1,900+ non-profit organisations and social enterprises** — detected **abnormal network activity on its servers on 30 November 2026** and disclosed the incident on **1 December**. Per its statement, preliminary investigation found that **some personal data had been queried without authorisation**, potentially including **names, dates of birth, telephone numbers, email addresses and mailing addresses** — which fields apply depends on the individual account and record. **No credit-card data was involved.**

As a precaution the platform **suspended the affected servers** to protect users' and **partner organisations'** data, began an in-depth investigation, and strengthened security measures. **The number of people affected has not been published**, and the platform was still verifying scope.

**The defining complexity:** Social Career is a **third-party data custodian**. It holds volunteer data *on behalf of* 1,900 partner organisations — charities, NGOs, social enterprises. That raises the question none of the first nine drills touch: **who is the "data user" under PDPO, who notifies whom, and who owns the apology?** A breach on a shared platform may create obligations distributed across 1,900 resource-poor organisations, coordinated through a small platform team.

**Note the verb:** the statement says data was **queried/accessed without authorisation** (曾被未經授權查詢) — it does not confirm exfiltration. Like Adventist, this is an exposure-risk case, not a confirmed one.

---

## 1. Triage & classification

### 1.1 Facts — confirmed vs not confirmed

| # | Fact | Confirmed? | Source |
|---|------|-----------|--------|
| 1 | Abnormal network activity on servers detected 30 Nov 2026 | ✅ Confirmed | Social Career statement |
| 2 | Disclosed 1 Dec 2026 | ✅ Confirmed | Social Career statement |
| 3 | Some personal data **queried without authorisation** (access, not confirmed exfiltration) | ✅ Confirmed (verbatim nuance) | Social Career statement |
| 4 | Potentially: names, DOB, telephone numbers, email addresses, mailing addresses — depending on account/record | ✅ Confirmed | Social Career statement |
| 5 | No credit-card data involved | ✅ Confirmed | Social Career statement |
| 6 | Affected servers **suspended** as a precaution | ✅ Confirmed | Social Career statement |
| 7 | Investigation launched; security measures strengthened | ✅ Confirmed | Social Career statement |
| 8 | Number of affected people: **not published** | ✅ Confirmed (as a non-finding) | Social Career statement / media |
| 9 | Platform scale: 160,000+ volunteers, 1,900+ partner organisations | ✅ Confirmed (platform's own figures) | Social Career site/app listings |
| 10 | Whether partner organisations' data was affected | ⚠️ **Open** — statement references protecting partner data, but scope unconfirmed | — |
| 11 | Gender included in the exposed fields | ⚠️ **Reported by one tracker**, not in the statement fields reviewed | — |
| 12 | PCPD and Police notification | ⚠️ **Not confirmed** in the sources reviewed | — |
| 13 | Whether the platform holds HKID numbers at all | ⚠️ Not published | — |
| 14 | Entry point / root cause | ⚠️ Not published | — |

### 1.2 Data classes & sensitivity

| Data class | Scale | Revocable? | Risk |
|---|---|---|---|
| Names + DOB | unpublished | No | Doxing, targeted phishing; volunteers are high-trust targets |
| Telephone numbers | unpublished | Partially | Smishing/vishing — "charity" pretexting is highly effective |
| Email + mailing addresses | unpublished | Email yes / mail no | Phishing plus physical-mail fraud |
| Partner-organisation data | ⚠️ unknown | — | If in scope, 1,900 orgs' operational and staff data |

> **Key structural insight:** no HKIDs, no financial data, no health data — at the data-class level this is **contact-grade**. Severity comes from **who** is affected (socially engaged, high-trust volunteers) and **how many** (platform-wide reach), not from the intrinsic sensitivity of any single field.

### 1.3 CIA scoring

| Axis | Score | Rationale |
|---|---|---|
| Confidentiality | **MEDIUM-HIGH** | Contact data at platform scale; partner-data scope unresolved |
| Integrity | **LOW** | No evidence of tampering |
| Availability | **MEDIUM** | Servers suspended — volunteer matching degraded in peak year-end season |

**Overall severity: MEDIUM-HIGH, provisional.** The open scope (headcount + partner-data status) is the main uncertainty; the data classes are contact-grade, not identity-grade.

---

## 2. Attack-vector hypothesis

> ⚠️ **Social Career has NOT published the entry point.** This section is explicitly *hypothesis*, with confidence levels, for training purposes only. Nothing here asserts what actually happened.

| ID | Hypothesis | Confidence | Basis | Counter-evidence |
|----|-----------|-----------|-------|------------------|
| H1 | **Server-level compromise** (unpatched host, exposed service, weak remote-access control) | **MEDIUM** | "Abnormal network activity on servers" + server suspension = infrastructure-level language | No infrastructure detail published |
| H2 | **Web-application vulnerability** in the matching platform | MEDIUM | The volunteer-facing web platform is the obvious data source | Statement emphasised servers, not the web application |
| H3 | **Third-party risk** / hosting-provider compromise | MEDIUM | Small NGO-platform teams commonly rely on managed hosting; supplier-breach pattern across the Nov surge | No supplier named |
| H4 | **Credential-based access** (phished or shared admin account) | MEDIUM | Small teams often have flat access structures and shared accounts | No credential detail published |

**Training takeaway:** H1 and H4 are the most likely for a resource-constrained NGO platform — and both point at the same root cause: **under-investment in baseline security**. The sector lesson isn't attacker sophistication; it's that civil-society platforms run on thin security budgets.

---

## 3. Incident response: Detect → Contain → Eradicate → Recover

### T+0 — Detection (30 Nov)
- Abnormal network activity on servers detected. Declare incident; convene war room.
- **Immediate unknowns:** affected headcount, whether partner data is in scope, access vs exfiltration.
- **Decisions:** suspend affected servers; notify regulators.

### T+0 → T+2h — Containment
- Suspend affected servers (done) — note this degrades volunteer matching for 160k users during peak year-end volunteering season.
- Rotate credentials; MFA-enforce admin routes.
- Preserve forensic evidence.
- **First custodian decision:** notify the 1,900 partner organisations *now* (before scope is known), or *after* you know whether their data was touched?

### T+2h → T+24h — Scope & forensics
- Map the blast radius: which datastores were reachable from the compromised servers?
- Establish whether partner-organisation data was affected (the explicitly open question).
- Begin the headcount assessment — on a 160k platform, the *potential* number dwarfs most other cases on this board.

### T+24h → T+72h — Public disclosure (1 Dec) & coordination
- Disclose with open-scope honesty: number affected not yet determined; partner-data involvement being verified.
- **The custodian coordination problem:** if partner data is in scope, 1,900 organisations may each hold notification duties. The platform cannot notify on behalf of 1,900 organisations without a legal basis.

### T+72h → T+1 week — Recovery & the apology question
- Restore services with hardened controls.
- If partner data was affected: coordinate a *single consistent* message across 1,900 organisations — while recognising each org owns its own relationship with its volunteers.
- **The apology question:** does Social Career apologise to volunteers directly, or do partner orgs apologise to their own volunteers? Likely both — but the sequencing and ownership must be negotiated, not assumed.

---

## 4. HK regulatory obligations

| Obligation | Applies? | Notes |
|---|---|---|
| **PDPO (Cap 486)** DPP1/DPP2/DPP4 | ✅ | Security safeguard duty owed to **data subjects**; Social Career is the **data user** and may also be a **data processor** for partner organisations; retention of volunteer data is a live DPP2 question |
| **PCPD breach notification** | ⚠️ Expected, **not confirmed** in sources reviewed | Voluntary notification under current law |
| **Police report** | ⚠️ Expected, **not confirmed** in sources reviewed | — |
| **Sector regulator** | ⚠️ **None equivalent** — no HKMA/IA analogue for charities | Coordination is voluntary, not mandated |
| **Mandatory-notification + fines proposal** | ⚠️ Prospective | Future-state timelines |

### The custodian twist: who is the "data user"?

Under PDPO, Social Career is the **data user** for the volunteer data it holds directly, and may act as a **data processor** for the 1,900 partner organisations whose volunteers it matches — the distinction that determines who notifies whom and who owns the apology.
- Under PDPO the **data user** is the entity that controls the collection, holding, processing or use of personal data. For volunteer data on Social Career's platform:
  - **Social Career** is clearly a data user for its own platform-registered volunteers.
  - Each of the **1,900 partner organisations** may *also* be a data user for *their* volunteers' data — holding independent PDPO duties for a breach on a system they do not control.
- **The distributed-notification problem:** 1,900 duties means 1,900 resource-poor organisations needing legal-grade breach notices. The platform can coordinate, but cannot absorb their duties.
- **Contractual layer:** what do the partner agreements say about security, breach notification and liability? If silent, the apology question is settled in relationships, not in law.

---

## 5. Hardening & lessons

### 5.1 Third-party-custodian security (the core lesson)
- A platform holding data *on behalf of* 1,900 organisations is **sector-level crown-jewel infrastructure** — it must be secured above its own size.
- Consider sector-shared security: a managed detection service funded across partner organisations, because no single NGO can afford enterprise security alone.

### 5.2 Baseline hygiene for resource-constrained platforms
- Server hardening: patching, no exposed services, key-based remote access, MFA everywhere.
- Automated backups with tested restore — a suspended server should not mean data loss.
- Web application firewall plus OWASP-Top-10-grade appsec on the matching platform.

### 5.3 Partner data segmentation
- Segment partner data per organisation so one compromise doesn't spill all 1,900 at once.
- Least privilege: a partner org should see only *its own* volunteers' data, never the whole platform.

### 5.4 Data retention (DPP2)
- Volunteers come and go; years of stale volunteer profiles should not sit in a live, reachable store. Apply retention schedules and auto-purge.
- Minimise collection: does the platform need mailing *and* email *and* phone for every volunteer?

### 5.5 Custodian contracts
- Partner agreements must specify: who is the data user, who notifies whom in a breach, liability allocation, and minimum security standards.
- Pre-negotiate the **apology/notification playbook** across the partner network so a breach doesn't trigger 1,900 ad-hoc responses.

### 5.6 Detect & respond
- Anomaly alerting on server network activity — this incident *was* detected; the question is how quickly and what triggered it.
- Pre-built comms for the "we are still verifying scope" window.

### CISSP domain map
| Domain | Primary controls |
|---|---|
| 1 — Security & Risk Mgmt | Custodian governance, sector coordination |
| 2 — Asset Security | Classification, retention, segmentation |
| 3 — Security Architecture | Per-organisation segmentation, crown-jewel posture |
| 4 — Comms & Network | Server hardening, WAF |
| 5 — IAM | MFA, least privilege, per-org access |
| 6 — Sec Assessment | Pentests, baseline audits |
| 7 — Sec Ops | Network anomaly detection, forensic readiness |
| 8 — SDLC | Platform appsec, contract-driven security |

---

## 6. Tabletop decision forks (for the next session)

1. **Notify partners now or after scope?** 1,900 organisations want to know today — but telling them before scope is known risks panic or premature disclosure. What is the trigger?
2. **Who owns the apology?** Platform, partner orgs, or both — in what sequence? Does the platform have standing to apologise for 1,900 orgs' volunteers?
3. **Distributed notification:** if partner data is in scope, how do 1,900 resource-poor NGOs produce compliant notices? Is a sector-coordinated template plus shared legal review the answer?
4. **The unpublished headcount:** is silence defensible, or is it itself a notification failure? How long is "still verifying" acceptable?
5. **Dual data-user duties:** if a partner org's volunteer data leaked via Social Career's servers, does the *partner* also owe a PDPO duty — and how do you help them meet it?
6. **Sector-scale fix:** how do you harden the whole civil-society sector (1,900 orgs) against the next platform breach, when no single org can afford enterprise security?

---

## Sources
- [inmediahk — 社職 statement text (1 Dec 2026)](https://www.inmediahk.net/frontpage/earning.tw/patreon.com/info%40abhk.org)
- [unwire — 2026 香港資料外洩時間線 (社職: detected 30 Nov, announced 1 Dec, headcount unpublished)](https://unwire.hk/hk-data-breach-2026/)
- [Social Career platform — 1,900+ NGOs / 160,000+ volunteers (own figures)](https://socialcareer.org/en/volunteer)
- Personal Data (Privacy) Ordinance (Cap. 486) — data-user concept
- PTS Managed Services — "Hong Kong Data Breaches 2026: The Latest Incidents, Tracked"

*This document is a training artefact compiled from public reporting. Not legal, regulatory or security advice. Not affiliated with Social Career.*

---

### 中英詞彙 Glossary

本文件以英文為主，中文詞彙按**香港繁體中文**慣例（書面語）。完整中英對照見 [glossary.md](../glossary.md)。
