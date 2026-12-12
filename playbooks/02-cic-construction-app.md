# Playbook 02 — Construction Industry Council · CIC APP Server Breach

> **機構名稱 (Entity)：** 建造業議會（Construction Industry Council）

> **Type:** Tabletop exercise (post-incident war-gaming)
> **Incident:** CIC APP server unauthorised access（未經授權存取） — detected 27 Nov 2026, disclosed 28 Nov 2026
> **Scale:** ~500,000 registered construction workers (preliminary) — roughly 85% of the registered workforce
> **Classification:** CRITICAL (mass identity-document numbers behind a single application)
> **Authored:** 7 Dec 2026
> **Status:** Exercise material only — not an official account of the incident

---

## 0. Executive summary

The Construction Industry Council (CIC) — a statutory body under the Construction Industry Council Ordinance (Cap. 587) — detected suspicious activity on the server of its **CIC APP** mobile application on 27 November 2026, and identified unauthorised access to personal data（個人資料）. Preliminary figures put **~500,000 registered construction workers** potentially affected — SCMP reporting characterised this as roughly **85% of the registered workforce**. Exposure（暴露風險／可能外洩） includes **names, dates of birth, gender, telephone numbers and identity-document numbers**. No financial data was involved.

The app was suspended and the incident reported to the Police.

**The defining complexity:** this is one of the largest single sets of non-revocable identifiers (HKIDs) disclosed in the November 2026 surge — and it sits behind *one application*. A statutory registration system effectively covering the whole of Hong Kong's registered construction workforce became a single point of data concentration and a single point of failure.

---

## 1. Triage & classification

### 1.1 Confirmed facts (as publicly disclosed)

| # | Fact | Source |
|---|------|--------|
| 1 | Suspicious activity detected on CIC APP server 27 Nov 2026 | CIC statement |
| 2 | Unauthorised access to personal data identified | CIC statement |
| 3 | ~500,000 registered workers may be affected (preliminary) — ~85% of registered workforce | CIC statement; SCMP |
| 4 | Data includes names, dates of birth, gender, telephone numbers, identity-document numbers | CIC statement |
| 5 | No financial data involved | CIC statement |
| 6 | App suspended | CIC statement |
| 7 | Reported to the Police | CIC statement / RTHK |

> **Not confirmed** in the CIC statement text available to us: appointment of an external forensic firm; notification of the PCPD or the Digital Policy Office. PCPD notification is *expected* under current arrangements, but should be treated as unverified until confirmed.

### 1.2 Data classes & sensitivity

| Data class | Scale | Revocable? | Risk |
|---|---|---|---|
| Identity-document numbers (HKID) | ~500,000 | **No** | Highest — mass impersonation/fraud exposure |
| Names + dates of birth | ~500,000 | No | Identity verification defeat, account takeover |
| Telephone numbers | in scope per CIC statement | Partially | Smishing, vishing, targeted fraud |
| Gender | in scope per CIC statement | N/A | Low marginal risk on its own; aids matching/pretexting |

### 1.3 CIA scoring

| Axis | Score | Rationale |
|---|---|---|
| Confidentiality | **CRITICAL** | ~500k non-revocable identifiers exposed from a single store |
| Integrity | **LOW–MED** | Registration data; no financial records; tampering could affect worker verification but not yet evidenced |
| Availability | **MEDIUM** | The app was suspended — operational impact on workers who rely on it for registration/verification functions |

**Overall severity: CRITICAL** — driven by the concentration and non-revocability of the identifier set, not by financial loss.

---

## 2. Attack-vector hypothesis

> ⚠️ **CIC has NOT published the entry point.** This section is explicitly *hypothesis*, with confidence levels, for training purposes only. Nothing here asserts what actually happened.

| ID | Hypothesis | Confidence | Basis | Counter-evidence |
|----|-----------|-----------|-------|------------------|
| H1 | **Application-layer vulnerability** in the mobile app / its backend API (IDOR, broken authz, SQLi) | **MEDIUM** | Single app server targeted; mass data extraction pattern consistent with API/object-level flaws | CIC said "app server," not "app API"; vector could be infra-level |
| H2 | **Third-party / supplier compromise** (app developer, hosting provider, maintenance vendor) | MEDIUM | Pattern across the same HK surge (EGL Tours was a supplier breach); apps are often outsourced | No supplier named by CIC |
| H3 | **Credential-based access** (stolen/phished admin or service account) | MEDIUM | High-volume extraction suggests an authenticated access path | No password-reset / account-lockout detail published |
| H4 | **Infrastructure misconfiguration** (exposed DB, unpatched server, open admin interface) | MEDIUM | "App server" language leaves open a server-level compromise | Root cause undisclosed |

**Training takeaway:** for a statutory registration body, H2 and H4 are the most governance-relevant — they implicate vendor risk and baseline ICT security policy, both squarely within DPO oversight.

---

## 3. Detect → Contain → Eradicate → Recover

### T+0 — Detection (27 Nov)
- Suspicious activity on the app server. Declare incident; convene war room.
- Initial unknown: whether the suspicious activity = confirmed data access (later confirmed).
- **Decisions:** suspend the app; engage a forensic firm; preserve evidence.

### T+0 → T+2h — Containment
- Suspend the app (done). Isolate the app server from the wider CIC network.
- Rotate credentials on all access paths to the server; enforce MFA on admin routes.
- Snapshot/forensic image before any remediation touches the host.
- Notify Police; establish whether PCPD notification is required and file it.

### T+2h → T+24h — Scope & forensics
- Map blast radius（影響範圍）: which datastore held the 500k worker records? Was it one DB?
- Determine extraction volume vs. access-only (disclosure says "access to personal data" — forensic goal is to establish exfiltration（資料竊取） vs. exposure).
- Identify whether the worker records are segmented from CIC's other systems (training, registration, site-safety).

### T+24h → T+72h — Expanded scope & public disclosure (28 Nov)
- Publish first statement. The preliminary "~500,000 may be affected" is deliberately conservative — flag that the number may revise up or down.
- Stand up a worker helpline + dedicated notification channel.
- Begin planning notification of a population that is large, mobile, and partly field-based.

### T+72h → T+1 week — Recovery & comms
- Restore the app with hardened controls, or rebuild if root cause is unresolved.
- Notify affected sub-populations (see §4).
- LegCo / statutory-body accountability comms; coordinate with the Digital Policy Office on government ICT security expectations.

---

## 4. HK regulatory obligations

| Obligation | Applies? | Notes |
|---|---|---|
| **PDPO (Cap. 486)** DPP1/DPP2/DPP4 | ✅ | Security safeguard duty engaged; retention of ~500k worker records (incl. those who left the industry) is a live DPP2 question |
| **PCPD breach notification** | ⚠️ expected, not confirmed | Current law is voluntary notification; PCPD may open a compliance check once notified |
| **Police report** | ✅ | Confirmed in CIC's statement |
| **Digital Policy Office (DPO)** | ⚠️ expected | Government ICT security oversight for statutory bodies; notification not confirmed publicly |
| **Construction Industry Council Ordinance (Cap. 587)** | ✅ | Establishes the CIC as a statutory body — drives accountability and reporting expectations |
| **Construction Workers Registration Ordinance (Cap. 583)** | ✅ | Registration system is statutory — identity verification is a legal requirement; this is the source of the "why we hold HKIDs" question |
| **Mandatory-notification + fines proposal** (announced 30 Nov 2026) | ⚠️ Prospective | Relevant to future-state timelines and penalties |

### The scale twist: notifying 500,000 field workers
- A construction workforce is mobile, shift-based, and not desk-bound — email is the wrong primary channel.
- Practical response: layered notification — SMS where numbers are held (CIC holds telephone numbers per its own statement), site-level notices via contractors, public notice + media, and a dedicated helpline.
- Under PDPO, CIC remains the data user（資料使用者） owing the duty; but the *reach* problem is operational, not legal.

---

## 5. Hardening & lessons

### 5.1 Identity-document minimization (the core lesson)
- **Do you need to store the full HKID（香港身份證）, or can it be tokenized/hashed after verification?** Registration law requires identity *verification*, not necessarily indefinite storage of the full number.
- If full HKIDs must be retained: per-record encryption（加密）, dedicated vault, strict access logging, break-glass access only.

### 5.2 Single-app concentration
- One app server holding ~500k worker records = unacceptable blast radius.
- Segment: registration data, training records, site-safety data should not co-locate on one accessible store.
- Apply least privilege（最小權限） so the app server holds only what its functions need live.

### 5.3 Data retention (DPP2)
- Workers who left the industry years ago — are they still in the live system? Apply retention schedules + auto-purge/archive.
- Align retention to statutory record-keeping needs, not "we might need it someday."

### 5.4 Application & API security
- Secure SDLC for the mobile app + backend; API authz testing (IDOR（不安全的直接物件引用）/BOLA), input validation, secret management.
- mTLS + scoped tokens for any B2B/partner API surface.

### 5.5 Supplier & infrastructure governance
- Third-party risk（第三方風險） assessment for app developers/hosters; contractual security clauses + audit rights.
- Server hardening against DPO baseline ICT security policy; patch management; no exposed admin interfaces.

### 5.6 Incident response (detect & respond)
- Volume anomaly alerting on bulk read paths (500k rows is loud).
- Runbook rehearsals for statutory-body incidents, including LegCo/media comms.

### CISSP domain map
| Domain | Primary controls |
|---|---|
| 1 — Security & Risk Mgmt | Governance, statutory-body accountability, breach policy |
| 2 — Asset Security | Data classification, retention, ID minimization/vaulting |
| 3 — Security Architecture | Segmentation, tokenization, blast-radius reduction |
| 4 — Comms & Network | Server isolation, mTLS |
| 5 — IAM | MFA, PAM, least privilege |
| 6 — Sec Assessment | Pentests, supplier assurance, DPO baseline compliance |
| 7 — Sec Ops | SIEM/UEBA, forensic readiness, runbooks |
| 8 — SDLC | Secure API/app development, secret management |

---

## 6. Tabletop decision forks (for the next session)

1. **T+0 app suspension:** the app is a worker-facing registration/verification tool — how do you balance containment（遏制／封鎖） vs. operational continuity for 500k workers?
2. **ID minimization:** could this breach have been non-critical if HKIDs were tokenized? Walk the legal constraint (Cap. 583 verification duty) vs. technical control.
3. **Notification at 500k scale:** SMS + site notices + helpline — what's the fastest defensible reach within 72h?
4. **Rebuild vs. patch:** do you restore the app or rebuild after a forensic finding of systemic weakness?
5. **Statutory-body comms:** who fronts the LegCo/media line — CIC, DPO, or the Development Bureau — and on what cadence?

---

## Sources
- [CIC statement, 28 Nov 2026 — as reported by RTHK ("App breach may expose 500,000 construction workers")](https://gbcode.rthk.hk/TuniS/news.rthk.hk/rthk/en/component/k2/1879607-20261128.htm)
- [TVB News — "Around 500,000 workers data leaked as hackers target construction body"](https://news.tvb.com/en/1208957-Around500000workersdataleakedashackerstargetconstructionbody)
- [SCMP — "Hong Kong construction sector hit by cyberattack affecting 500,000 registered workers"](https://www.scmp.com/news/hong-kong/society/article/3376132/hong-kong-construction-sector-hit-cyberattack-affecting-85-registered-workers)
- [Construction Industry Council Ordinance (Cap. 587)](https://www.elegislation.gov.hk/hk/cap587) · [Construction Workers Registration Ordinance (Cap. 583)](https://www.elegislation.gov.hk/hk/cap583)
- PCPD statements; PTS Managed Services — "Hong Kong Data Breaches 2026: The Latest Incidents, Tracked"

*This document is a training artefact compiled from public reporting. Not legal, regulatory or security advice. Not affiliated with the Construction Industry Council.*

---

## 詞彙對照及釋義

| 英文術語 | 中文 | 信心分 | 來源 | 定義 |
|---|---|---|---|---|
| personal data | 個人資料 | L5 | 《個人資料（私隱）條例》第2條 | 可直接或間接辨識在世人士身分的資料。 |
| data user | 資料使用者 | L5 | 《個人資料（私隱）條例》 | 控制個人資料收集、持有、處理或使用的人。 |
| unauthorised access | 未經授權存取 | L4 | 政府新聞公報用語 | 未獲授權而進入或查閱系統或資料。 |
| access | 存取／查閱 | L4 | 業界通用 | 進入並讀取資料，但不必然取走資料。 |
| exposure | 暴露風險／可能外洩 | L4 | PCPD 用語（「可能外洩」） | 資料處於可能被未獲授權者接觸的狀態。 |
| exfiltration | 資料竊取 | L4 | 業界通用 | 資料被未獲授權者實際取走。 |
| HKID | 香港身份證 | L5 | 官方用語 | 香港身份證明文件。 |
| encryption | 加密 | L4 | 業界通用 | 以密碼演算法將資料轉換為不可讀形式。 |
| least privilege | 最小權限 | L4 | 業界通用 | 僅授予完成職務所需的最小權限。 |
| third-party risk | 第三方風險 | L3 | 自撰 | 因外判商或合作夥伴而產生的安全風險。 |
| blast radius | 影響範圍 | L3 | 自撰 | 單一事故所能波及的系統與資料範圍。 |
| IDOR | 不安全的直接物件引用 | L3 | 自撰 | 應用程式授權缺陷，容許存取未獲授權的物件。 |
| confidentiality / integrity / availability (CIA) | 保密性／完整性／可用性 | L4 | 業界通用 | 資訊安全三大要素。 |
| incident response | 事故應變 | L3 | 自撰 | 對安全事故的準備、偵測、應對與復原流程。 |
| containment | 遏制／封鎖 | L3 | 自撰 | 隔離事故，阻止其進一步擴散。 |
| eradication | 根除 | L3 | 自撰 | 移除事故成因及殘留。 |
| recovery | 復原 | L3 | 自撰 | 恢復受影響系統並驗證其完整性。 |
| threat vector / attack vector | 威脅途徑／攻擊途徑 | L3 | 自撰 | 攻擊者用以入侵系統的路徑或方法。 |

---

完整中英對照及定義見 [glossary.md](../glossary.md)。
