# Playbook 06 — Manulife Hong Kong · Doctor-Facing Application Breach

> **機構名稱 (Entity)：** 宏利（Manulife (International) Limited）

> **Type:** Tabletop exercise (live-triage drill — data classes still under assessment at disclosure)
> **Incident:** Manulife HK — unauthorised access to a non-customer-facing application, identified 3 Dec 2026, PCPD notified 4 Dec 2026, disclosed 6 Dec 2026
> **Scale:** 68,667 clients + 6,578 agents (~75,245 people) potentially affected (PCPD)
> **Classification:** HIGH (medical-submission data via a trusted-third-party surface; scope still TBD)
> **Authored:** 9 Dec 2026
> **Status:** Exercise material only — not an official account of the incident

---

## 0. Executive summary

Manulife Hong Kong identified on **3 December 2026** unauthorised access to **an application not used directly by customers**. The application holds information on some clients and agents. Per the PCPD, the application was **primarily used by doctors to submit forms and medical data**, and the incident may affect **68,667 clients and 6,578 agents** — approximately **75,245 people**. The company was still confirming which data types were involved at the time of disclosure.

Manulife stated: **no passwords** were involved; the application is **not part of its core IT systems**; core services continue unaffected. It blocked the unauthorised access, suspended and shut down the application, and notified **law enforcement, privacy and regulatory authorities in both Hong Kong and Macau**. The PCPD received the notification on **4 December** and has opened a compliance review.

**The defining complexity:** this is a **trusted-third-party surface** — doctors, not customers, are the day-to-day users. It is B2B2C: one doctor's submission is a proxy for many customer records. A compromise here isn't a customer-portal problem, so the standard "harden the portal" reflex aims at the wrong system. And because scope was *still open at disclosure*, this drill runs as a **T+0 triage under incomplete information**, not a post-mortem.

---

## 1. Triage & classification

### 1.1 Facts — confirmed vs not confirmed

| # | Fact | Confirmed? | Source |
|---|------|-----------|--------|
| 1 | Unauthorised access to a non-customer-facing application, identified 3 Dec | ✅ Confirmed | Manulife notice |
| 2 | Application primarily used by **doctors** to submit forms and medical data | ✅ Confirmed | PCPD |
| 3 | 68,667 clients + 6,578 agents potentially affected (~75,245 total) | ✅ Confirmed (PCPD figures) | PCPD |
| 4 | **No password data** involved | ✅ Confirmed | Manulife notice |
| 5 | Application not part of core IT systems; core services unaffected | ✅ Confirmed | Manulife notice |
| 6 | Unauthorised access blocked; application suspended and shut down | ✅ Confirmed | Manulife notice |
| 7 | PCPD notified **4 Dec**; compliance review opened | ✅ Confirmed | PCPD |
| 8 | Law enforcement notified | ✅ Confirmed (generic wording "law enforcement") | Manulife notice |
| 9 | **Macau** privacy/regulatory authorities also notified | ✅ Confirmed | Manulife notice |
| 10 | Insurance Authority specifically named as notified | ⚠️ **Not named** — media reports "regulatory authorities" in HK and Macau; IA not specified | — |
| 11 | Which data types were involved | ⚠️ **Still being confirmed** at disclosure | Manulife notice |
| 12 | Entry point / root cause | ⚠️ Not published | — |
| 13 | Exfiltration vs access-only | ⚠️ Not published | — |
| 14 | Whether agent and client data sit in the same store | ⚠️ Not published | — |

### 1.2 Data classes & sensitivity (provisional — scope open)

| Data class | Likely present? | Revocable? | Risk |
|---|---|---|---|
| Medical form data (submitted by doctors) | **Likely** (PCPD: "forms and medical data") | No | Health-data exposure; claims fraud; targeted extortion |
| Client identity + policy details | Likely (68,667 clients in scope) | Partially | Phishing, policy fraud, account takeover |
| Agent data (6,578) | Likely (agents in scope) | Partially | BEC/vishing against agents |
| Passwords | **No** (explicitly ruled out) | — | — |

> The data-type assessment was *in progress at disclosure*. A triage-grade classification is all we can honestly produce — and that's the drill: lead with unknowns rather than invent precision.

### 1.3 CIA scoring (provisional)

| Axis | Score | Rationale |
|---|---|---|
| Confidentiality | **HIGH** | Medical submission data via doctor accounts; ~75k people in scope; data types unresolved |
| Integrity | **MEDIUM** | No evidence of tampering, but medical forms are high-value targets for alteration (claims fraud) |
| Availability | **LOW** | App is non-core and already shut down; business continues |

**Overall severity: HIGH — provisional.** Could revise up (if diagnoses are confirmed exposed) or down (if only form metadata). "HIGH, under active assessment" is the honest posture.

---

## 2. Attack-vector hypothesis

> ⚠️ **Manulife has NOT published the entry point.** This section is explicitly *hypothesis*, with confidence levels, for training purposes only. Nothing here asserts what actually happened.

| ID | Hypothesis | Confidence | Basis | Counter-evidence |
|----|-----------|-----------|-------|------------------|
| H1 | **Compromised doctor account** (phished/stolen credential on a trusted submitter) | **MEDIUM-HIGH** | The app's users are doctors; one trusted account is a proxy for many records; "no passwords" ruled out password *exposure*, not account abuse | A single account would more likely yield a subset than ~75k records |
| H2 | **Application-layer vulnerability** (broken authz / IDOR in the submission app) | **MEDIUM** | Broad exposure suggests system-level access, not one account | No application-vulnerability detail published |
| H3 | **Third-party risk** / vendor compromise (app developer or medical-network integrator) | MEDIUM | Non-core apps are often vendor-built; supplier-breach pattern across the Nov surge | No supplier named |
| H4 | **Credential stuffing** against doctor/agent logins | MEDIUM | High-volume access across many records | "No password data involved" argues against a credential dump |

**Training takeaway:** H1 and H2 demand opposite containment. H1 → re-authenticate the *doctor population*. H2 → patch/rebuild the *application*. Until forensics converge, both must happen — exactly the resource tension in §3.

---

## 3. Incident response: Detect → Contain → Eradicate → Recover (run at T+0 with open scope)

### T+0 — Detection (3 Dec)
- Unauthorised access identified on the doctor-facing submission app.
- **Open unknowns:** data types, exfiltration vs access, entry point.
- **Decisions:** block external access; suspend the app; convene war room; notify PCPD (same day or next).

### T+0 → T+2h — Containment under uncertainty
- Block external access (done); suspend and shut down app use (done) — note this also blocks *legitimate doctor submissions*, a medical-workflow cost.
- Rotate credentials on the app's access paths; MFA-enforce any remaining admin route.
- Preserve forensic evidence while scope is still forming.
- Provisional comms: "investigating; no passwords involved; core services unaffected."

### T+2h → T+24h — Scope & triage (PCPD notified 4 Dec)
- **Digital forensics:** determine which records were reachable through the compromised surface.
- Classify the population: clients (68,667) · agents (6,578) · **doctors** (the submitters — a third, easily overlooked population).
- If H1: map every submission made by the compromised account(s) — that defines the record set.
- PCPD compliance review begins. **Flag the Macau nexus:** Macau-resident clients/agents trigger a separate regulator and a separate legal regime.

### T+24h → T+72h — Public disclosure (6 Dec)
- Disclose with explicit "data types still being assessed" language — the honest posture.
- Notify potentially affected clients/agents *without over-committing* on what was exposed.
- Guidance: "no passwords involved; be alert to suspicious policy/claims communications."

### T+72h → T+1 week — Converged scope & recovery
- As the data-type assessment closes, refine severity and notification detail.
- Restore the application only after re-authenticating the doctor population and hardening.
- Issue targeted notifications by confirmed data class (medical data → higher-sensitivity messaging).

---

## 4. HK regulatory obligations

| Obligation | Applies? | Notes |
|---|---|---|
| **PDPO (Cap 486)** DPP1/DPP2/DPP4 | ✅ | Health data is high-sensitivity; security safeguard duty engaged |
| **PCPD breach notification + compliance review** | ✅ Confirmed | Notified 4 Dec; review opened |
| **Law enforcement** | ✅ Confirmed (generic) | Which agency not specified |
| **Insurance Authority (IA)** | ⚠️ **Expected, not named** | Manulife is an authorised insurer; IA conduct/cybersecurity expectations apply, but IA notification is not specified in the sources reviewed |
| **Macau — Personal Data Protection Act (Lei 8/2005)** | ✅ Confirmed (notification made) | Manulife notified Macau authorities; Macau-resident data subjects trigger a separate regime and regulator |
| **Mandatory-notification + fines proposal** | ⚠️ Prospective | Future-state timelines |

### The trusted-third-party twist: doctors as data submitters
- The application's *users* (doctors) are neither staff nor customers — they are external professionals acting as data-entry proxies for customers.
- **Who owes the PDPO duty?** Manulife (the data user) — but *reach* to data subjects runs through doctors. Notification planning must consider whether doctors themselves (as account holders) are also affected parties.
- **Contractual layer:** doctor/medical-network agreements should carry security obligations — a breach here is partly a *third-party assurance* failure.
- **Cross-border layer:** a single HK application can create two regulatory workstreams (Hong Kong + Macau). The disclosure clock and content may differ per jurisdiction.

---

## 5. Hardening & lessons

### 5.1 Trusted-third-party surface security (the core lesson)
- Doctor- and agent-facing systems need the **same** IAM rigour as customer-facing ones — they often get less, because they're treated as "internal tools."
- Enforce MFA on every doctor/agent account; no exceptions for external partners.
- Per-account submission audit trails — so a compromised account's record set is instantly scoped.

### 5.2 Medical-data handling
- Health data in transit and at rest: encrypt, restrict to need-to-know, and never co-locate with marketing/CRM data.
- Tokenize where the business process allows; minimise what a doctor's submission *retains* after underwriting.

### 5.3 Application & vendor governance
- Non-core apps are usually vendor-built — extend supplier assurance to **every** internet-facing app, not just core systems.
- Secure SDLC + authz testing (IDOR/BOLA) on the submission app; patch cadence owned by the vendor with contractual teeth.

### 5.4 Segmentation and shadow IT
- "Not part of core infrastructure" cuts both ways: it limits blast radius (good) but may place the app outside core security monitoring (bad). Bring shadow-IT applications into the security perimeter.

### 5.5 Detection & response
- Volume anomaly alerting on submission read paths (~75k records is loud).
- Pre-built "scope still being assessed" comms templates — the detection-to-disclosure gap must be defensible.
- Jurisdiction matrix pre-drafted: which regulator, which clock, for which data subject population.

### CISSP domain map
| Domain | Primary controls |
|---|---|
| 1 — Security & Risk Mgmt | Insurer governance, cross-border obligations, breach comms |
| 2 — Asset Security | Medical-data classification, retention |
| 3 — Security Architecture | **Network segmentation**, shadow-IT on-boarding |
| 4 — Comms & Network | External-access controls, mTLS for partners |
| 5 — IAM | MFA for doctors/agents, PAM, least privilege |
| 6 — Sec Assessment | Vendor assurance, application pentests |
| 7 — Sec Ops | Submission anomaly detection, forensic readiness |
| 8 — SDLC | Secure submission-app development, authz testing |

---

## 6. Tabletop decision forks (for the next session)

1. **T+0 suspension cost:** shutting the app stops doctor submissions — medical-workflow impact vs containment. What degradation window is acceptable?
2. **Communicating an open scope:** how do you notify ~75k people when you *don't yet know* what was exposed — without triggering panic or over-committing?
3. **The doctor population:** are the submitting doctors themselves "affected individuals" under PDPO? If so, who notifies them, and how?
4. **H1 vs H2 tension:** re-authenticate all doctors (disruptive) vs patch the application (technical) — which first when both must happen?
5. **The 3 Dec → 6 Dec gap:** PCPD was notified 4 Dec but the public learned on 6 Dec. Is a 3-day assessment window defensible for medical data? What triggers earlier disclosure?
6. **Cross-border notification:** Macau authorities were notified alongside Hong Kong. Who owns the Macau workstream, and does its disclosure clock differ?

---

## Sources
- [The Standard — "PCPD says Manulife info security incident may expose 74,000 clients' and agents' data"](https://www.thestandard.com.hk/news/article/350606/)
- [RTHK — 宏利有應用程式疑遭黑客入侵 (6 Dec 2026)](https://news.rthk.hk/rthk/ch/component/k2/1880487-20261206.htm)
- [HKET — 資料外洩｜宏利有應用程式疑被黑客入侵 (6 Dec 2026)](https://news.hket.com/article/4236396/)
- [on.cc — 宏利App遭未經授權存取 涉6.8萬客戶及6千經紀個資 (6 Dec 2026)](https://hk.on.cc/hk/bkn/cnt/news/20261206/bkn-20261206160611787-1206_00822_001.html)
- Manulife Hong Kong — information security incident notice (6 Dec 2026)
- PCPD — breach notification acknowledgement + compliance review (4 Dec 2026)
- Macau Personal Data Protection Act (Lei 8/2005) — cross-border context
- PTS Managed Services — "Hong Kong Data Breaches 2026: The Latest Incidents, Tracked"

*This document is a training artefact compiled from public reporting. Not legal, regulatory or security advice. Not affiliated with Manulife (International) Limited.*

---

### 中英詞彙 Glossary

本文件以英文為主，中文詞彙按**香港繁體中文**慣例（書面語）。完整中英對照見 [glossary.md](../glossary.md)。
