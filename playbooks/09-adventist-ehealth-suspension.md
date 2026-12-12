# Playbook 09 — Hong Kong Adventist Hospital · Web Portal Exposure + Prolonged eHealth Suspension

> **機構名稱 (Entity)：** 香港港安醫院—司徒拔道（Hong Kong Adventist Hospital, Stubbs Road）

> **Type:** Tabletop exercise (post-incident war-gaming, live-status drill)
> **Incident:** HK Adventist Hospital – Stubbs Road — unusual network activity on external web portal, detected 18 Nov 2026, disclosed 1 Dec 2026
> **Scale:** 1,244 patients and other individuals
> **Classification:** HIGH (HKID（香港身份證） + passport numbers（護照號碼） = travel-identity exposure（暴露風險／可能外洩）; eHealth suspension **still active** as at 9 Dec 2026)
> **Authored:** 9 Dec 2026
> **Status:** Exercise material only — not an official account of the incident

---

## 0. Executive summary

Hong Kong Adventist Hospital – Stubbs Road (HKAH-SR) detected **unusual network activity on its external web portal on 18 November 2026** and announced the incident on **1 December**. Per the Department of Health's statement, an initial investigation showed an **unauthorised access（未經授權存取）** attempt — an unauthorised programme attempted to bypass the external portal's intended access control mechanism, potentially exposing personal data（個人資料）.

Potentially affected data — self-service **pre-admission registration** details of **1,244 patients and other individuals**: ward and bed, name, patient number, gender, attending doctor's name, payment method, **Hong Kong Identity Card number, passport number**, date of birth, and remarks. The hospital stated **no clinical records, diagnostic reports, treatment notes, credit-card details or payment details** were involved, and clinical services run normally. It reported the incident to the PCPD and the Police.

**Critical qualifier:** the hospital also stated that, at that stage, **no evidence showed the data had been downloaded, used, further accessed or published**. This is an *exposure-risk* case, not a confirmed exfiltration（資料竊取） — a distinction that must drive the severity and notification language, and one that distinguishes it from HKICPA.

The **Health Bureau suspended the hospital's eHealth connection on 1 December** as a precaution, noting the web portal has no direct connection to eHealth and no evidence eHealth was compromised. As at **9 December the suspension remains in place — "until further notice"** — making HKAH-SR the **longest-running eHealth suspension** of the November–December surge (QHMS: 3 days; Gleneagles: 7 days).

**The defining complexity (twofold):**

1. **Travel-identity exposure.** HKID + passport numbers together are a *cross-border* identity kit. Combined with name and DOB they support document forgery, immigration-status impersonation and travel-adjacent fraud — and a passport number is far harder to reissue than a phone number. No prior drill on this board has the passport dimension.
2. **The prolonged regulator outage.** On **day nine** with the plug still out, the question is no longer "how do we contain this" but *"what does the regulator need to see that we haven't produced, and why hasn't it been produced yet?"*

---

## 1. Triage & classification

### 1.1 Facts — confirmed vs not confirmed

| # | Fact | Confirmed? | Source |
|---|------|-----------|--------|
| 1 | Unusual network activity on external web portal detected 18 Nov 2026 | ✅ Confirmed | HKAH-SR / DH |
| 2 | Public announcement 1 Dec 2026; DH notified 1 Dec | ✅ Confirmed | HKAH-SR / DH |
| 3 | Mechanism: an **unauthorised programme attempted to bypass the portal's intended access control** | ✅ Confirmed (initial investigation) | DH |
| 4 | 1,244 patients and other individuals in scope | ✅ Confirmed | HKAH-SR / DH |
| 5 | Data: ward and bed, name, patient number, gender, attending doctor's name, payment method, HKID, **passport number**, DOB, remarks | ✅ Confirmed | DH |
| 6 | No clinical records, diagnostic reports, treatment notes, card or payment details | ✅ Confirmed | HKAH-SR |
| 7 | **No evidence at that stage of data being downloaded, used, further accessed or published** | ✅ Confirmed (as a non-finding) | HKAH-SR |
| 8 | Clinical services running normally | ✅ Confirmed | HKAH-SR |
| 9 | Reported to PCPD + Police | ✅ Confirmed | HKAH-SR |
| 10 | eHealth connection suspended 1 Dec, as precaution | ✅ Confirmed | Health Bureau |
| 11 | Portal has no direct connection to eHealth; no evidence eHealth compromised | ✅ Confirmed | Health Bureau |
| 12 | **Suspension still active as at 9 Dec ("until further notice")** | ✅ Confirmed (live status) | eHRO resumption table |
| 13 | Whether passport numbers are full or partial | ⚠️ Not published | — |
| 14 | Which vulnerability class / CVE the access-control bypass exploited | ⚠️ Not published | — |
| 15 | Why the 18 Nov → 1 Dec gap before public disclosure and DH notification | ⚠️ Not published | — |
| 16 | Full eHRO reconnection criteria and HKAH-SR's submission status | ⚠️ Not published | — |

### 1.2 Data classes & sensitivity

| Data class | Scale | Revocable? | Risk |
|---|---|---|---|
| Identity document numbers (HKID) | 1,244 | **No** | Identity theft, account takeover |
| **Passport numbers** | 1,244 | **No (practically)** | **Travel-identity fraud, document forgery, cross-border impersonation** |
| Names + DOB | 1,244 | No | Identity-verification defeat; pairs with the document numbers |
| Patient numbers | 1,244 | No | Record-lookup abuse, targeted medical phishing |
| Attending doctor's name | 1,244 | No | Spear-phishing with credible clinical context |
| Ward and bed | 1,244 | No | Reveals admission/treatment context — clinically suggestive |
| Payment method | 1,244 | Partially | Fraud targeting the *method* (no card numbers) |
| Gender + remarks | 1,244 | N/A | Remarks may carry clinically sensitive content |

### 1.3 CIA scoring

| Axis | Score | Rationale |
|---|---|---|
| Confidentiality | **HIGH** | HKID + passport + DOB + ward/bed = identity, travel and admission context in one record set. Small headcount, very high per-record value |
| Integrity | **LOW** | No evidence of tampering; pre-admission data is a low-write surface |
| Availability | **MEDIUM** | Clinical services normal, but eHealth suspension imposes continuity friction on shared record access |

**Overall severity: HIGH** — but explicitly an **exposure-risk** rating, not a confirmed-compromise one. Per-record sensitivity is the highest of any small-headcount case on this board.

---

## 2. Attack-vector hypothesis

> ⚠️ **The hospital has NOT published the vulnerability class.** DH's statement confirms the *mechanism* — an unauthorised programme attempting to bypass the portal's access control — but not *how*. Everything below is hypothesis, for training only.

| ID | Hypothesis | Confidence | Basis | Counter-evidence |
|----|-----------|-----------|-------|------------------|
| H1 | **Access-control bypass / web-application vulnerability** in the pre-admission portal (broken authz, IDOR, forced browsing, endpoint exposure) | **HIGH** | DH explicitly describes an attempt to bypass the portal's access-control mechanism | The specific flaw class is undisclosed |
| H2 | **Credential-based access** (stolen/phished portal admin or service account) | MEDIUM | An authenticated account would reach the full registration store | DH frames it as bypassing control, not logging in legitimately |
| H3 | **Third-party risk** / vendor compromise (portal developer or hosting provider) | MEDIUM | Hospital portals are commonly vendor-built and hosted | No supplier named |
| H4 | **Exposed database / misconfigured storage** behind the portal | LOW–MED | Direct storage access would also yield bulk registration data | DH frames the vector as the portal's access control |

**Training takeaway:** H1 is now formally supported — this is one of the few drills where the *mechanism class* is officially described. What remains unknown is the specific flaw. The 13-day gap (18 Nov → 1 Dec) means any assessment window must be scrutinised: what was known, when, and what triggered disclosure?

---

## 3. Incident response: Detect → Contain → Eradicate → Recover

### T+0 — Detection (18 Nov)
- Unusual network activity detected on the external web portal.
- **The fork that defines this incident:** declare an incident and notify, or investigate quietly? The 18 Nov → 1 Dec window is what the drill interrogates.
- Begin forensic capture; scope the pre-admission registration store.

### T+0 → T+2h — Containment
- Isolate the portal; block external access to the affected endpoints.
- Rotate credentials on all portal access paths; MFA-enforce admin routes.
- Preserve evidence — especially web-server and application logs that show the bypass attempts.
- Map the 1,244-record store and confirm whether any read actually succeeded.

### T+2h → T+24h — Scope & forensics
- Establish exposure vs access vs download: DH/HKAH-SR said no evidence of download — that finding must be *evidenced*, not merely asserted.
- Treat the **passport-number sub-population** as the priority: different harm profile (travel fraud) from the HKID population.
- Prepare for Health Bureau / DH notification and the eHealth decision.

### T+24h → T+72h — Disclosure & suspension (1 Dec)
- Announce; notify PCPD + Police; DH issues its follow-up statement.
- **Health Bureau suspends the eHealth connection** — precaution, not a finding.
- Manage the narrative precisely: eHealth was *not* compromised; the portal has no direct eHealth connection; suspension is precautionary.
- **Start the reconnection package on day one** — not on day five.

### T+72h → day 9 — The prolonged suspension (the drill's centre of gravity)
- QHMS restored after 3 days; Gleneagles after 7. HKAH-SR is **still suspended on day nine**.
- **The day-nine question:** what has the eHRO asked for that hasn't been delivered?
  - Independent cybersecurity assessment of the incident and internal systems?
  - Demonstrable proof of portal ↔ eHealth isolation (data-flow diagrams, segmentation evidence)?
  - Remediation completed *and* verified — not just planned?
- Every suspended day carries reputational cost ("the hospital is cut off") and clinical-workflow friction for patients whose records live in eHealth.
- **Note the pattern:** the eHRO has now suspended *three* providers indefinitely (Adventist, Prince Philip Dental Hospital, Senior Citizen Home Safety Association) while restoring two quickly — the differentiator is demonstrable containment（遏制／封鎖）, not breach size.

### Day 9 → Recovery
- Submit the reconnection package; coordinate messaging on why the suspension lasted.
- Restore the portal with hardened controls; verify no persistence.

---

## 4. HK regulatory obligations

| Obligation | Applies? | Notes |
|---|---|---|
| **PDPO (Cap 486)** DPP1/DPP2/DPP4 | ✅ | Security safeguard duty owed to **data subjects**; the hospital is the **data user**; pre-admission data = personal data |
| **PCPD breach notification** | ✅ Confirmed | Notified |
| **Police report** | ✅ Confirmed | Cybercrime reporting |
| **Department of Health** | ✅ Confirmed | Notified 1 Dec; DH "follows up" and requires an investigation report |
| **Health Bureau / eHRO (Cap. 625)** | ✅ Confirmed | **Active suspension** — longest-running on the board |
| **Mandatory-notification + fines proposal** | ⚠️ Prospective | Future-state timelines |

### The travel-identity twist: passport numbers change the response

Under PDPO the hospital is the **data user（資料使用者）** owing duties to the **data subjects（資料當事人）** whose pre-admission records were exposed — a duty unchanged by the loss of passport numbers, but whose harm profile is not.
- HKID theft = domestic fraud risk. **Passport-number theft = cross-border identity risk**: document forgery, immigration impersonation, travel-booking fraud across jurisdictions.
- The PDPO duty is unchanged, but the *harm profile* is not. The 1,244 should receive guidance that specifically addresses passport-related fraud — not generic "monitor your accounts" advice.
- **Lesson:** when passport numbers are in scope, notification isn't "your data was exposed" — it's "your *travel identity* may be abused."

---

## 5. Hardening & lessons

### 5.1 Pre-admission portal security (the core lesson)
- Pre-admission registration is a **high-sensitivity, low-visibility** surface: it collects full identity *and* travel documents, yet is rarely treated as crown-jewel infrastructure.
- Apply the same IAM, WAF and application-security rigour as clinical systems. "It's just a web form" is how access-control bypasses survive.

### 5.2 Travel-identity minimisation
- Does pre-admission *need* the passport number at registration, or can it be captured at check-in and tokenized afterwards? Minimise both the retention window and the store.
- If passport numbers must be retained: encrypt at rest, dedicated vault, strict access logging, auto-purge post-admission.

### 5.3 eHealth-connection assurance (the restoration lever)
- Maintain demonstrable isolation between the web portal and eHealth-connected systems.
- Pre-build the **reconnection-evidence package** — independent assessment, isolation proof, remediation verification — so a suspension is measured in days, not weeks. HKAH-SR's day-nine status is the cautionary case.

### 5.4 Detection & response
- "Unusual network activity" on a portal collecting identity + travel documents should trigger incident declaration by default, not a monitored-and-waited status. The 13-day gap is a defence burden.
- Alert on bulk reads of registration records: 1,244 is small but *high-value*, so threshold-based volume alerting alone will miss it — use sensitivity-weighted alerting.

### 5.5 Comms under regulator suspension
- Pre-draft the "suspension is precautionary; eHealth was not compromised" message — now needed three times in one month.
- Have a day-seven/day-fourteen narrative ready that explains persistence without disclosing forensic detail prematurely.

### CISSP domain map
| Domain | Primary controls |
|---|---|
| 1 — Security & Risk Mgmt | Regulator relationship, comms under suspension |
| 2 — Asset Security | Travel-identity classification, minimisation |
| 3 — Security Architecture | Portal–eHealth isolation, **network segmentation** |
| 4 — Comms & Network | WAF, external-access controls |
| 5 — IAM | MFA, PAM, least privilege |
| 6 — Sec Assessment | Pentests, independent eHealth assurance |
| 7 — Sec Ops | Sensitivity-weighted alerting, **digital forensics** readiness |
| 8 — SDLC | Portal hardening, tokenization |

---

## 6. Tabletop decision forks (for the next session)

1. **The 18 Nov → 1 Dec gap:** unusual activity detected 18 Nov, public announcement and DH notification on 1 Dec. What happened in those 13 days, and is that window defensible for a hospital portal holding passport numbers? Note this is a **disclosure gap**, not **dwell time（潛伏時間）**: when the intruder first entered is unknown — detection on 18 Nov does not bound the intrusion.
2. **Passport-number response:** how does notification for 1,244 people differ when *passport numbers* are in scope? Who do you tell them to contact — Immigration, Police, their bank, the travel-booking platforms?
3. **Day nine:** what does the eHRO need that hasn't been produced? Walk the reconnection package from the regulator's chair.
4. **Proving isolation:** how do you *demonstrate* "the web portal has no direct connection to eHealth" — and what would make that claim fail under scrutiny?
5. **Exposure vs exfiltration:** "no evidence of download" is a non-finding, not proof of safety. How do you communicate that honestly without either alarming or reassuring falsely?
6. **Small but sharp:** 1,244 people is small by headcount. Does that change the regulatory response, or does per-record sensitivity (HKID + passport) override volume?

---

## Sources
- [DH — "DH follows up on data security incident of Hong Kong Adventist Hospital – Stubbs Road" (1 Dec 2026)](https://www.info.gov.hk/gia/general/202612/01/P2026120100817.htm)
- [衞生署正跟進香港港安醫院—司徒拔道資料安全事件 (1 Dec 2026)](https://sc.isd.gov.hk/TuniS//www.info.gov.hk/gia/general/202612/01/P2026120100808.htm)
- [Health Bureau — eHealth connection suspension statement (1 Dec 2026)](https://www.info.gov.hk/gia/general/202612/01/P2026120100818.htm)
- [eHealth — suspension/resumption table for healthcare providers (live status)](https://www.ehealth.gov.hk/en/whats-new/new/suspended-hcp.html)
- [HK01 — 跑馬地港安醫院網站遭入侵 衞生署促交調查報告 暫停連接醫健通 (1 Dec 2026)](https://www.hk01.com/%E7%A4%BE%E6%9C%83%E6%96%B0%E8%81%9E/60417110/)
- Electronic Health System Ordinance (Cap. 625) [formerly the Electronic Health Record Sharing System Ordinance]
- PTS Managed Services — "Hong Kong Data Breaches 2026: The Latest Incidents, Tracked"

*This document is a training artefact compiled from public reporting. Not legal, regulatory or security advice. Not affiliated with Hong Kong Adventist Hospital – Stubbs Road.*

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
| passport number | 護照號碼 | L5 | 官方用語 | 護照上的編號。 |
| identity document number | 身份證明文件號碼 | L5 | 政府表格用語 | 身份證明文件上的編號。 |
| digital forensics | 數碼法理鑑證 | L5 | 香港警務處 | 以科學方法檢驗數碼證據，以供調查及呈堂之用。 |
| encryption | 加密 | L4 | 業界通用 | 以密碼演算法將資料轉換為不可讀形式。 |
| tokenization | 代碼化 | L4 | 支付業界通用 | 以無意義代碼取代敏感資料，使原值不可還原。 |
| multi-factor authentication (MFA) | 多重身份認證 | L5 | 數字政策辦公室（「智方便」） | 要求兩種或以上驗證因素的認證機制。 |
| privileged access management (PAM) | 特權存取管理 | L4 | 業界通用 | 管理及監控特權帳戶存取的機制。 |
| least privilege | 最小權限 | L4 | 業界通用 | 僅授予完成職務所需的最小權限。 |
| network segmentation | 網絡分隔 | L4 | 業界通用 | 將網絡劃分為多個區段以限制橫向移動。 |
| third-party risk | 第三方風險 | L3 | 自撰 | 因外判商或合作夥伴而產生的安全風險。 |
| incident response | 事故應變 | L3 | 自撰 | 對安全事故的準備、偵測、應對與復原流程。 |
| containment | 遏制／封鎖 | L3 | 自撰 | 隔離事故，阻止其進一步擴散。 |
| eradication | 根除 | L3 | 自撰 | 移除事故成因及殘留。 |
| recovery | 復原 | L3 | 自撰 | 恢復受影響系統並驗證其完整性。 |
| threat vector / attack vector | 威脅途徑／攻擊途徑 | L3 | 自撰 | 攻擊者用以入侵系統的路徑或方法。 |
| dwell time | 潛伏時間 | L3 | 自撰 | 攻擊者由入侵至被發現之間的潛伏時間。 |

---

完整中英對照及定義見 [glossary.md](../glossary.md)。
