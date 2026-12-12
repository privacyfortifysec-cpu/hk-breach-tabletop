# Playbook 05 — Hong Kong Shue Yan University · Dual-System Intrusion

> **機構名稱 (Entity)：** 香港樹仁大學（Hong Kong Shue Yan University）

> **Type:** Tabletop exercise (post-incident war-gaming)
> **Incident:** HKSYU — two systems attacked, both discovered 30 Nov 2026, publicly reported 1 Dec 2026
> **Scale:** >700 users total (WebSIMS: 227 accounts with passwords changed + data exposed; PG admissions: 490 users)
> **Classification:** MEDIUM-HIGH (partial ID-card numbers + simultaneous multi-system intrusion)
> **Authored:** 9 Dec 2026
> **Status:** Exercise material only — not an official account of the incident

---

## 0. Executive summary

Hong Kong Shue Yan University (HKSYU) discovered on **30 November 2026** that its **WebSIMS** student information system had suffered **unauthorised access（未經授權存取）**, with the **passwords of 227 users changed** and **personal data（個人資料）** exposed: student names, **partial HKID（香港身份證） numbers**, correspondence addresses, student and emergency-contact telephone numbers, and departments of study. **On the same day**, the **research postgraduate admission system** was also attacked, exposing the names and contact details of **490 users**. No credit-card or similar financial data was involved.

The university reported the matter publicly on **1 December**.

**The defining complexity:** this is not "a breach" — it's **two intrusions, overlapping in time, discovered together**. The organisation's incident-response（事故應變） model, staffing, and forensic budget were built for *one* incident. Two simultaneous live intrusions mean duplicated triage, contested ownership of the same forensic resources, and an ordering decision: *which system do you investigate first when both are live?* That is an organisational problem, not a technical one.

---

## 1. Triage & classification

### 1.1 Facts — confirmed vs not confirmed

| # | Fact | Confirmed? | Source |
|---|------|-----------|--------|
| 1 | WebSIMS intrusion discovered 30 Nov 2026 | ✅ Confirmed | HKSYU / media |
| 2 | PG admission system attacked the **same day** | ✅ Confirmed | HKSYU / media |
| 3 | Exactly **two** systems involved — no third reported | ✅ Confirmed | media |
| 4 | 227 WebSIMS users had their passwords **changed**, with data exposed as a result | ✅ Confirmed (the fact of the change) | HKSYU / media |
| 5 | WebSIMS data: student names, **partial** HKID numbers, correspondence addresses, student + emergency-contact phones, department of study | ✅ Confirmed | HKSYU / media |
| 6 | PG admission system: names + contact details of 490 users | ✅ Confirmed | HKSYU / media |
| 7 | No credit-card / financial data involved | ✅ Confirmed | HKSYU / media |
| 8 | Total affected: >700 users (227 + 490) | ✅ Confirmed (derived) | — |
| 9 | Public reporting 1 Dec 2026 | ✅ Confirmed | media date |
| 10 | **Who changed the 227 passwords** — attacker, or university as containment | ⚠️ **Ambiguous.** Source wording is passive ("passwords were changed"); media reads it as attacker-initiated account takeover | — |
| 11 | PCPD and Police notification | ⚠️ **Not confirmed** in the coverage reviewed | — |
| 12 | Same attacker vs two separate actors | ⚠️ Not published | — |
| 13 | Coordinated vs coincidental | ⚠️ Not published | — |
| 14 | Entry point for either system | ⚠️ Not published | — |

### 1.2 Data classes & sensitivity

| Data class | Scale | Revocable? | Risk |
|---|---|---|---|
| **Partial** HKID numbers | some of 227 | **No** — partial, but identifying in combination | Identity-verification defeat when paired with name + contact data |
| Names + addresses | 227 + 490 | No | Doxing, targeted phishing, physical-world fraud |
| Student + emergency-contact phones | 227 | Partially | Vishing/smishing — "emergency" pretexts against parents and contacts |
| Departments of study | 227 | No | Spear-phishing with academic context |
| Passwords (changed) | 227 | Yes | Account takeover; credential-stuffing risk wherever reused |

### 1.3 CIA scoring

| Axis | Score | Rationale |
|---|---|---|
| Confidentiality | **MEDIUM-HIGH** | Partial ID numbers + contact data across two systems; no financial data |
| Integrity | **HIGH** | 227 password changes constitute a **write** to the identity system — whether attacker- or admin-initiated, the identity store was altered at scale |
| Availability | **MEDIUM-HIGH** | 227 users locked out of WebSIMS until reset |

**Overall severity: MEDIUM-HIGH.** The integrity hit (mass password changes) and the *dual-incident* pattern drive severity more than the data itself.

---

## 2. Attack-vector hypothesis

> ⚠️ **HKSYU has NOT published either entry point.** This section is explicitly *hypothesis*, with confidence levels, for training purposes only. Nothing here asserts what actually happened.

| ID | Hypothesis | Confidence | Basis | Counter-evidence |
|----|-----------|-----------|-------|------------------|
| H1 | **Single attacker, two entry points** — one actor compromised WebSIMS and the PG system by different means | **MEDIUM** | Same-day discovery, same organisation, same data-extraction goal | Different tech stacks and data sets; could be two actors |
| H2 | **Two independent attackers** — coincidental overlap in the same surge window | LOW–MED | The November surge hit many HK organisations; HKSYU drew two | Same-day, same-org coincidence is statistically suspicious |
| H3 | **Third-party risk** / shared infrastructure-vendor compromise — common platform, hosting, or admin/SSO path | MEDIUM | Would explain simultaneous discovery | No common vendor named |
| H4 | **Credential-stuffing / password-reuse** against student accounts (WebSIMS) plus an opportunistic admissions-system breach | MEDIUM | Mass password changes are a classic account-takeover signature | "Partial ID numbers" exposure suggests system-level access, not merely account-level |

**Training takeaway:** the *ordering* of investigation depends on the hypothesis. If H1 (single actor), hunt for a pivot path between systems. If H2 (two actors), run two fully separate investigations. If H3 (shared infra), you have one root cause. Until that converges, you run **all three in parallel** — which is precisely the resource-contention problem in §3.

---

## 3. Incident response: Detect → Contain → Eradicate → Recover

### T+0 — Detection (30 Nov, two discoveries)
- WebSIMS anomaly discovered (mass password changes).
- PG admission system anomaly discovered separately (data exposure（暴露風險／可能外洩）).
- **First decision of the incident:** one incident or two? The answer changes everything downstream.

### T+0 → T+2h — Triage under contention
- **Immediate containment（遏制／封鎖） on both systems in parallel:**
  - WebSIMS: lock affected accounts, force resets, freeze writes to the identity store.
  - PG system: suspend the admission portal, rotate credentials.
- **Resource allocation decision:** split the IR team into two tracks, or sequence them? (If one team, which system first?)
- Establish who is the single accountable incident owner — dual incidents create two candidate owners.

### T+2h → T+24h — Forensics (contested)
- Two forensic workstreams compete for the same analysts, log infrastructure, and leadership attention.
- **Ordering decision (the heart of this drill):**
  - WebSIMS carries the *integrity* problem (passwords changed) — active account-takeover risk.
  - PG system carries the *data* problem (490 records) — confidentiality risk.
  - **For WebSIMS first:** live credential threat; the attacker may still hold access.
  - **For PG first:** data may already be exfiltrated; evidence preservation is time-critical.
- Both arguments are defensible; the organisation must choose **and state the rationale** — that record is what the post-incident review judges.

### T+24h → T+72h — Public disclosure (1 Dec) & convergence
- Disclose both together (as HKSYU did) or separately? Combined disclosure controls the narrative but risks conflating two incidents with different scopes.
- Notify affected sub-populations: 227 WebSIMS users (password + data) vs 490 PG applicants (contact data only).
- Converge the investigation: pivot-path analysis on WebSIMS, entry-vector analysis on PG.

### T+72h → T+1 week — Recovery & comms
- Restore both systems with hardened controls; verify no persistence in either.
- Student helpline + specific guidance for the 227 on credential-stuffing（憑證填充） risk.
- Post-incident review: did the single-incident IR model hold under dual load? What broke first?

---

## 4. HK regulatory obligations

| Obligation | Applies? | Notes |
|---|---|---|
| **PDPO (Cap 486)** DPP1/DPP2/DPP4 | ✅ | Security safeguard duty owed to **data subjects**; the university is the **data user**; two data-holder systems, duty engaged on both |
| **PCPD breach notification** | ⚠️ Expected, **not confirmed** | Voluntary notification under current law; not confirmed in the coverage reviewed |
| **Police report** | ⚠️ Expected, **not confirmed** | As above |
| **Education Bureau** | ⚠️ Context only | Private university; no HKMA/IA-equivalent sector regulator |
| **Mandatory-notification + fines proposal** | ⚠️ Prospective | Future-state timelines |

### The dual-incident twist: notification granularity

Under PDPO, the university is the **data user（資料使用者）** owing notification duties to the **data subjects（資料當事人）** across both systems — a duty that differs by population: the 227 with password changes versus the 490 with contact-data exposure.
- Two systems, two populations, two risk profiles. A single combined notice risks **over-notifying** (the 490 PG applicants had no password exposure) or **under-explaining** (the 227 WebSIMS users need specific credential-stuffing guidance).
- Best practice: one incident umbrella, **two tailored notifications**.

---

## 5. Hardening & lessons

### 5.1 The IR model question (the core lesson)
- **Is your incident-response plan single-threaded?** Two simultaneous intrusions exhaust it. Build for **N concurrent incidents**: role assignment, analyst surge capacity, shared-but-segmented forensic resources.
- Define the **ordering doctrine in advance** — integrity-first (active access) vs confidentiality-first (exfiltrated data) — rather than deciding it at T+2h under pressure.

### 5.2 Identity-system integrity (WebSIMS)
- Password-change **volume** should trip an alert immediately: mass writes to an identity store are a signature, not noise.
- Enforce MFA（多重身份認證） on student accounts; monitor credential stuffing (rate-limit logins, breached-password checks).
- Partial ID numbers still identify when combined with name and contact data — minimize what student-facing systems retain.

### 5.3 Admissions-system security (PG)
- Applicant portals are public-facing and seasonal — treat them as high-exposure, low-hardening surfaces.
- Retention: apply admission-cycle schedules; purge applicant contact data once the cycle closes.

### 5.4 Shared infrastructure & access
- If both systems shared a platform or SSO (H3), one compromise becomes two breaches. Segment and isolate identity providers.
- No shared admin credentials across systems; per-system MFA + PAM（特權存取管理）.

### 5.5 Detect & respond
- UEBA on login anomalies: location, volume, password-change bursts.
- Rehearse the **dual-incident** scenario specifically — most organisations never drill it.

### CISSP domain map
| Domain | Primary controls |
|---|---|
| 1 — Security & Risk Mgmt | Multi-incident IR model, ordering doctrine |
| 2 — Asset Security | Classification, retention, ID-number minimization |
| 3 — Security Architecture | System segmentation, SSO isolation |
| 4 — Comms & Network | Login anomaly detection, credential-stuffing defence |
| 5 — IAM | MFA, per-system credentials, PAM |
| 6 — Sec Assessment | Pentests across both attack surfaces |
| 7 — Sec Ops | UEBA, forensic surge capacity, runbooks |
| 8 — SDLC | Secure portal development, identity-store hardening |

---

## 6. Tabletop decision forks (for the next session)

1. **One incident or two?** At T+0, do you declare a single "HKSYU intrusion" umbrella or two separate incidents? What does each choice do to funding, comms, and regulatory reporting?
2. **Ordering doctrine:** WebSIMS (live integrity threat) vs PG admissions (exfiltrated confidentiality) — which first, and what is your *stated rationale*?
3. **Split the team or sequence?** Two thin parallel workstreams, or one sequential with full coverage? What triggers a surge?
4. **Combined vs separate disclosure:** one notice or two? What does a combined notice cost the 490 versus the 227 in clarity?
5. **Single attacker vs two:** what evidence would converge this fastest — and what do you do differently under each hypothesis until it does?
6. **The 227 altered accounts:** regardless of who changed the passwords, treat them as compromised. Do you proactively warn those users about credential-stuffing risk on *non-university* services?

---

## Sources
- [Sing Tao / 星島頭條 — 樹仁大學資訊系統遭入侵 逾700名用戶資料外洩 (1 Dec 2026)](https://www.stheadline.com/zh-hans/society/3642962/)
- [Ming Pao — 資料外泄｜盤點過去3個月機構資料外泄一覽 (7 Dec 2026)](https://news.mingpao.com/ins/%e7%86%b1%e9%bb%9e/article/20261207/s00024/1796614320461/)
- [Silent Majority — 樹仁大學遭黑客入侵 700用戶資料外洩 (1 Dec 2026)](https://silentmajority.hk/articles/1041770)
- HKSYU statement (via media reporting), 1 Dec 2026
- PTS Managed Services — "Hong Kong Data Breaches 2026: The Latest Incidents, Tracked"

*This document is a training artefact compiled from public reporting. Not legal, regulatory or security advice. Not affiliated with Hong Kong Shue Yan University.*

---

## 詞彙對照及釋義

| 英文術語 | 中文 | 信心分 | 來源 | 定義 |
|---|---|---|---|---|
| personal data | 個人資料 | L5 | 《個人資料（私隱）條例》第2條 | 可直接或間接辨識在世人士身分的資料。 |
| data subject | 資料當事人 | L5 | 《個人資料（私隱）條例》 | 個人資料所關乎的當事人。 |
| data user | 資料使用者 | L5 | 《個人資料（私隱）條例》 | 控制個人資料收集、持有、處理或使用的人。 |
| unauthorised access | 未經授權存取 | L4 | 政府新聞公報用語 | 未獲授權而進入或查閱系統或資料。 |
| access | 存取／查閱 | L4 | 業界通用 | 進入並讀取資料，但不必然取走資料。 |
| exposure | 暴露風險／可能外洩 | L4 | PCPD 用語（「可能外洩」） | 資料處於可能被未獲授權者接觸的狀態。 |
| exfiltration | 資料竊取 | L4 | 業界通用 | 資料被未獲授權者實際取走。 |
| confidentiality / integrity / availability (CIA) | 保密性／完整性／可用性 | L4 | 業界通用 | 資訊安全三大要素。 |
| HKID | 香港身份證 | L5 | 官方用語 | 香港身份證明文件。 |
| credential stuffing | 憑證填充 | L3 | 自撰 | 利用外洩憑證大量嘗試登入的攻擊。 |
| phishing | 網絡釣魚 | L4 | 業界通用（HKCERT 亦用） | 偽冒機構發出訊息，誘騙受害人提供資料或開啟惡意連結。 |
| multi-factor authentication (MFA) | 多重身份認證 | L5 | 數字政策辦公室（「智方便」） | 要求兩種或以上驗證因素的認證機制。 |
| privileged access management (PAM) | 特權存取管理 | L4 | 業界通用 | 管理及監控特權帳戶存取的機制。 |
| third-party risk | 第三方風險 | L3 | 自撰 | 因外判商或合作夥伴而產生的安全風險。 |
| incident response | 事故應變 | L3 | 自撰 | 對安全事故的準備、偵測、應對與復原流程。 |
| containment | 遏制／封鎖 | L3 | 自撰 | 隔離事故，阻止其進一步擴散。 |
| eradication | 根除 | L3 | 自撰 | 移除事故成因及殘留。 |
| recovery | 復原 | L3 | 自撰 | 恢復受影響系統並驗證其完整性。 |
| threat vector / attack vector | 威脅途徑／攻擊途徑 | L3 | 自撰 | 攻擊者用以入侵系統的路徑或方法。 |

---

完整中英對照及定義見 [glossary.md](../glossary.md)。
