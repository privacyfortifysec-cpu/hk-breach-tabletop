# Playbook 03 — Quality HealthCare Medical Services · Database Unauthorised Access

> **機構名稱 (Entity)：** 卓健醫療（Quality HealthCare Medical Services）

> **Type:** Tabletop exercise (post-incident war-gaming)
> **Incident:** Quality HealthCare Medical Services (QHMS) — unauthorised access（未經授權存取） to a personal-information database; PCPD notified 26 Nov 2026, public disclosure 30 Nov 2026
> **Scale:** ~300,000 people (PCPD preliminary)
> **Classification:** CRITICAL (mass HKID（香港身份證） numbers + eHealth system-wide precautionary suspension)
> **Authored:** 8 Dec 2026
> **Status:** Exercise material only — not an official account of the incident

---

## 0. Executive summary

Quality HealthCare Medical Services (QHMS) — a major private medical services group (clinics, diagnostics, health screening) — identified unauthorised access to **personal data（個人資料）** held in one of its databases. The Privacy Commissioner indicated on preliminary information that **~300,000 people may be affected**, with exposed data including **names, HKID numbers, dates of birth, telephone numbers, gender, medical record numbers（醫療紀錄號碼）, registration numbers and company numbers — but not health/clinical data**.

QHMS blocked the unauthorised access and reset its server and database credentials. The **Department of Health** demanded a detailed report within four weeks. Critically, the **Health Bureau's Electronic Health Record Office (eHRO) suspended QHMS's connection to eHealth** — the territory-wide electronic health record sharing system — on 30 November, despite the affected database having **no direct connection to eHealth**. The connection was **restored on 3 December**, after QHMS submitted an investigation report including security assessments by independent cybersecurity experts.

**The defining complexity:** this is a *sector-wide containment（遏制／封鎖）* scenario. The victim's own containment (credential reset, access blocking) is standard; the novel element is a **third-party regulator pulling access to shared national health infrastructure** as a precaution — and then deciding when to restore it. The regulator's published suspension table shows this is a **risk-based** test, not a blanket one (§4).

---

## 1. Triage & classification

### 1.1 Facts — confirmed vs not confirmed

| # | Fact | Confirmed? | Source |
|---|------|-----------|--------|
| 1 | Unauthorised access to personal info in one database | ✅ Confirmed | QHMS notification / eHRO |
| 2 | ~300,000 people may be affected (preliminary) | ✅ Confirmed (prelim) | PCPD |
| 3 | Data includes names, HKID numbers, DOB, phone, gender, medical record numbers, registration numbers, company numbers | ✅ Confirmed (prelim) | PCPD |
| 4 | **Not** health/clinical data | ✅ Confirmed | PCPD |
| 5 | Access blocked; server + database credentials reset | ✅ Confirmed | PCPD |
| 6 | Department of Health required a detailed report within 4 weeks | ✅ Confirmed | DH / media |
| 7 | eHealth connection suspended by eHRO, 30 Nov 2026 | ✅ Confirmed | Health Bureau / eHRO |
| 8 | eHealth connection **resumed 3 Dec 2026** | ✅ Confirmed | eHRO resumption notice |
| 9 | Database has no direct connection to eHealth | ✅ Confirmed | Health Bureau |
| 10 | Reported to relevant law enforcement and regulatory authorities | ✅ Confirmed (wording: "law enforcement and regulatory authorities") | Health Bureau |
| 11 | PCPD received breach notification **26 Nov 2026** | ✅ Confirmed | PCPD |
| 12 | Independent cybersecurity experts engaged; security assessments submitted with the report | ✅ Confirmed | eHRO |
| 13 | Exact internal detection date | ⚠️ Not published (on or before 26 Nov) | — |

### 1.2 Data classes & sensitivity

| Data class | Scale | Revocable? | Risk |
|---|---|---|---|
| HKID numbers | ~300,000 | **No** | Mass impersonation/fraud exposure |
| Names + DOB | ~300,000 | No | Identity-verification defeat |
| Telephone numbers | ~300,000 | Partially | Smishing, vishing, fake-clinic fraud |
| Gender | ~300,000 | N/A | Low marginal risk alone; aids matching/pretexting |
| Medical record numbers | ~300,000 | **No** | Targeted medical-identity fraud, record-lookup abuse |
| Registration numbers, company numbers | subset | No | Corporate/beneficiary linkage; strengthens identity profiles |
| Clinical health data | **None** | — | Not exposed (explicitly stated) |

### 1.3 CIA scoring

| Axis | Score | Rationale |
|---|---|---|
| Confidentiality | **CRITICAL** | ~300k non-revocable identifiers + medical record numbers |
| Integrity | **LOW–MED** | Credentials reset; no evidence of tampering; record numbers could enable false claims |
| Availability | **MEDIUM** | eHealth link suspended 3 days (30 Nov → 3 Dec); clinic workflows impacted |

**Overall severity: CRITICAL.** Absence of clinical data tempers the *privacy* harm, but 300k HKIDs + medical record numbers + a healthcare brand is a phishing goldmine.

---

## 2. Attack-vector hypothesis

> ⚠️ **QHMS has NOT published the entry point.** This section is explicitly *hypothesis*, with confidence levels, for training purposes only. Nothing here asserts what actually happened.

| ID | Hypothesis | Confidence | Basis | Counter-evidence |
|----|-----------|-----------|-------|------------------|
| H1 | **Database exposure / misconfiguration** (publicly reachable DB, weak auth, missing network controls) | **MEDIUM** | "One of its databases" targeted; healthcare databases are frequently exposed via misconfigured infrastructure | QHMS reset "server and database credentials" — suggests an auth-level issue, not pure network exposure |
| H2 | **Credential-based access** (stolen/phished admin or service account) | **MEDIUM** | Credential reset as first response implies access via account compromise | No password-reuse / lockout detail published |
| H3 | **Third-party / supplier compromise** (clinic-management vendor, health-screening partner) | MEDIUM | Pattern across the same HK surge; healthcare groups have large vendor ecosystems | No supplier named |
| H4 | **Web-application vulnerability** in a patient-facing portal/app | LOW–MED | Consistent with data-at-scale extraction from a customer touchpoint | QHMS said "database," not "portal" |

**Training takeaway:** H1 vs H2 diverge sharply on hardening. H1 points to infrastructure hygiene + segmentation; H2 points to IAM/PAM（特權存取管理）. The "credential reset" detail leans H2, but only forensics would converge it.

---

## 3. Detect → Contain → Eradicate → Recover (with confirmed dates)

### Before 26 Nov — Detection
- Unauthorised access identified in a personal-information database. Declare incident; convene war room.
- Unknown: exfiltration（資料竊取） vs access; actual affected headcount.
- **Decision:** notify the PCPD. *(PCPD received the notification on 26 Nov.)*

### 26 → 30 Nov — Containment (victim-side)
- Block the access path; reset all server and database credentials.
- Isolate the affected database from clinic operational systems (appointment, billing, records).
- Preserve forensic evidence before remediation overwrites it.
- Engage independent cybersecurity experts; begin the report the DH will demand.

### 30 Nov — Sector-wide containment (the novel part)
- QHMS notifies the Health Bureau's **eHRO**.
- **eHRO suspends the eHealth connection the same day** — despite no evidence eHealth was compromised, and the database having no direct eHealth link.
- Rationale: protect shared national health infrastructure from potential lateral movement, even unproven.
- QHMS now runs **two** comms tracks: (a) its patients' data, (b) the public perception that "eHealth was hacked" (it wasn't).
- PCPD publishes preliminary figures (~300k) late on 30 Nov.

### 30 Nov → 3 Dec — Restoration
- QHMS submits a detailed investigation report to eHRO, including security assessments of the incident and of its internal systems by independent cybersecurity experts.
- eHRO completes its security risk assessment of the eHealth connection.
- **Connection resumed 3 December** — a 3-day suspension.

### 3 Dec onward — Recovery & comms
- Restore internal systems with hardened controls; verify no persistence.
- Layered notification of affected individuals (see §4).
- DH 4-week report clock continues.

---

## 4. HK regulatory obligations

| Obligation | Applies? | Notes |
|---|---|---|
| **PDPO (Cap. 486)** DPP1/DPP2/DPP4 | ✅ | Security safeguard duty owed to **data subjects**; QHMS is the **data user**; retention of 300k records (incl. former patients) is a live DPP2 question |
| **PCPD breach notification** | ✅ Confirmed | Notified 26 Nov; PCPD published preliminary figures |
| **Department of Health** | ✅ Confirmed | Detailed report required within 4 weeks — healthcare sector oversight |
| **Health Bureau / eHRO — Electronic Health System Ordinance (Cap. 625)** | ✅ Confirmed | Connection suspended 30 Nov, resumed 3 Dec after expert-backed report |
| **Law enforcement** | ✅ Confirmed | QHMS reported the incident to "relevant law enforcement and regulatory authorities" |
| **Mandatory-notification + fines proposal** (announced 30 Nov 2026) | ⚠️ Prospective | Relevant to future-state timelines and penalties |

### The eHealth twist: containment by the regulator — and it's selective

Under PDPO, Quality HealthCare is the **data user（資料使用者）** owing notification and response duties to the **data subjects（資料當事人）** whose records were exposed — a duty that exists independently of the eHealth suspension.

The eHRO's published suspension table makes the decision logic visible. This is the single best artefact in this drill, because it shows a **risk-based test**, not a reflexive one:

| Healthcare provider | Incident notified | Suspended | Resumed |
|---|---|---|---|
| Gleneagles Hospital Hong Kong | 23 Nov 2026 | 23 Nov 2026 | 30 Nov 2026 |
| Quality HealthCare Medical Services | 30 Nov 2026 | 30 Nov 2026 | **3 Dec 2026** |
| Hong Kong Adventist Hospital – Stubbs Road | 1 Dec 2026 | 1 Dec 2026 | **Until further notice** |
| Hong Kong Baptist Hospital | 4 Dec 2026 | **No suspension required** after assessment | — |

Two lessons:
1. **Suspension is a judgement, not a sentence.** Baptist was assessed and needed no suspension; QHMS was restored in 3 days; Adventist remained cut off indefinitely. The variable is how well the provider can demonstrate that the eHealth connection itself is contained.
2. **Comms risk is structural.** The public hears "eHealth suspended for QHMS" and concludes eHealth was breached. The Bureau and the provider must coordinate one clear message: *no direct connection; precautionary; assess and restore.*

---

## 5. Hardening & lessons

### 5.1 Healthcare data concentration
- 300k records (HKIDs + medical record numbers) in one accessible database = unacceptable blast radius（影響範圍）.
- Segment clinical, administrative and billing data; least privilege（最小權限） per store.

### 5.2 Identity-document minimization
- Is the full HKID required post-verification? Tokenize/hash where law permits.
- Medical record numbers: treat as sensitive identifiers — encrypt, vault, restrict lookup to clinical need-to-know.

### 5.3 Database & infrastructure security
- No publicly reachable databases; network segmentation（網絡分隔） + strict ingress rules.
- Credential vaulting + MFA（多重身份認證） + PAM for DB admin accounts; no standing broad-read credentials.
- Database activity monitoring (DAM) + volume anomaly alerting (300k reads is loud).

### 5.4 eHealth-connection assurance (the restoration lever)
- Prove isolation between the eHealth connection and internal systems — this is precisely what gates restoration.
- Maintain current data-flow diagrams and a pre-built evidence pack so "no direct connection" is **demonstrable on day one**, not reconstructed under pressure.
- Treat the provider's ability to *evidence* containment as a continuity control, not a compliance chore.

### 5.5 Third-party risk (healthcare vendor ecosystem)
- Clinic-management, diagnostics and screening vendors: contractual security clauses + audit rights.
- Vendor inventory + criticality mapping before the next incident.

### 5.6 Incident response & comms
- Pre-built comms playbook for "regulator suspends our shared-system access."
- Patient helpline + proactive smishing/vishing warnings (medical-context phishing is highly effective).

### CISSP domain map
| Domain | Primary controls |
|---|---|
| 1 — Security & Risk Mgmt | Governance, sector-trust comms, breach policy |
| 2 — Asset Security | Data classification, retention, ID/record-number minimization |
| 3 — Security Architecture | Segmentation, eHealth isolation, tokenization |
| 4 — Comms & Network | Ingress rules, mTLS, DB network controls |
| 5 — IAM | MFA, PAM, least privilege, credential vaulting |
| 6 — Sec Assessment | Pentests, supplier assurance, eHealth assurance |
| 7 — Sec Ops | DAM, SIEM/UEBA, **digital forensics** readiness, runbooks |
| 8 — SDLC | Secure DB/app development, secret management |

---

## 6. Tabletop decision forks (for the next session)

1. **T+0 containment vs. clinic availability:** credential reset on live clinic systems — what degrades first, and how do you triage patient-care continuity?
2. **Disclosure cadence:** PCPD was notified 26 Nov but public disclosure came 30 Nov. Defend that 4-day gap — or was it too slow?
3. **"~300,000 may be affected" sizing:** how do you build a notification plan around a number that may revise materially?
4. **eHealth suspension comms:** who fronts the message — QHMS or the Health Bureau — and how do you stop the "eHealth was hacked" narrative?
5. **The restoration evidence pack:** what must you be able to *show* the eHRO within 24 hours to get a suspension lifted? (Adventist's "until further notice" is the cautionary case.)
6. **Medical record numbers without clinical data:** what's the residual risk, and what countermeasures (fraud flags, record-lookup alerts) are proportionate?

---

## Sources
- [Health Bureau — "Health Bureau suspends Quality HealthCare Medical Services' eHealth system connection" (30 Nov 2026)](https://www.info.gov.hk/gia/general/202611/30/P2026113000679.htm)
- [news.gov.hk — "QHMS access to eHealth restored" (3 Dec 2026)](https://www.news.gov.hk/eng/2026/12/20261203/20261203_190650_594.html)
- [eHealth — suspension/resumption table for healthcare providers](https://www.ehealth.gov.hk/en/whats-new/new/suspended-hcp.html)
- [TVB News — "Quality HealthCare's eHealth access suspended due to data breach"](https://news.tvb.com/tc/1209332-QualityHealthCareseHealthaccesssuspendedduetodatabreach)
- [The Standard — "Quality HealthCare's eHealth access suspended following cybersecurity incident"](https://www.thestandard.com.hk/news/article/350042/Quality-HealthCares-eHealth-access-suspended-following-cybersecurity-incident)
- PCPD preliminary statement (30 Nov 2026); Department of Health reporting requirement
- Electronic Health System Ordinance (Cap. 625) — formerly the Electronic Health Record Sharing System Ordinance, renamed by the 2025 amendment
- PTS Managed Services — "Hong Kong Data Breaches 2026: The Latest Incidents, Tracked"

*This document is a training artefact compiled from public reporting. Not legal, regulatory or security advice. Not affiliated with Quality HealthCare Medical Services.*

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
| HKID | 香港身份證 | L5 | 官方用語 | 香港身份證明文件。 |
| medical record number | 醫療紀錄號碼 | L5 | PCPD 用語 | — |
| health data | 健康資料 | L5 | PCPD 用語 | — |
| encryption | 加密 | L4 | 業界通用 | 以密碼演算法將資料轉換為不可讀形式。 |
| tokenization | 代碼化 | L4 | 支付業界通用 | 以無意義代碼取代敏感資料，使原值不可還原。 |
| multi-factor authentication (MFA) | 多重身份認證 | L5 | 數字政策辦公室（「智方便」） | 要求兩種或以上驗證因素的認證機制。 |
| privileged access management (PAM) | 特權存取管理 | L4 | 業界通用 | 管理及監控特權帳戶存取的機制。 |
| least privilege | 最小權限 | L4 | 業界通用 | 僅授予完成職務所需的最小權限。 |
| network segmentation | 網絡分隔 | L4 | 業界通用 | 將網絡劃分為多個區段以限制橫向移動。 |
| supplier assurance | 供應商保證 | L3 | 自撰 | 確保供應商符合安全標準的管理措施。 |
| third-party risk | 第三方風險 | L3 | 自撰 | 因外判商或合作夥伴而產生的安全風險。 |
| incident response | 事故應變 | L3 | 自撰 | 對安全事故的準備、偵測、應對與復原流程。 |
| containment | 遏制／封鎖 | L3 | 自撰 | 隔離事故，阻止其進一步擴散。 |
| eradication | 根除 | L3 | 自撰 | 移除事故成因及殘留。 |
| recovery | 復原 | L3 | 自撰 | 恢復受影響系統並驗證其完整性。 |
| threat vector / attack vector | 威脅途徑／攻擊途徑 | L3 | 自撰 | 攻擊者用以入侵系統的路徑或方法。 |
| blast radius | 影響範圍 | L3 | 自撰 | 單一事故所能波及的系統與資料範圍。 |
| digital forensics | 數碼法理鑑證 | L5 | 香港警務處 | 以科學方法檢驗數碼證據，以供調查及呈堂之用。 |

---

完整中英對照及定義見 [glossary.md](../glossary.md)。
